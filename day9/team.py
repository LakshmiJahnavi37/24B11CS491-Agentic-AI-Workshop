
import json
import logging

from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from tools import llm
from agents import sales, marketing, owner_approval, operations, decline


log = logging.getLogger("team")


# Shared state between all agents
class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


# Supervisor decision structure
class Decision(BaseModel):
    next: Literal["marketing", "sales", "operations", "FINISH"]
    reason: str = Field(description="One short reason")


SUPERVISOR_PROMPT = """
You manage the Sweet Crumbs team.

Choose who works next.

- marketing: The OWNER asks for a post, offer or promotion text.
  Messages starting with "Owner:" are marketing requests.

- sales: A CUSTOMER asks a question or wants to order.

- operations: A complete order exists and has not been processed.

- FINISH: The request has been fully handled.

Each worker acts at most once per request.
"""


decider = llm.with_structured_output(Decision)


# Supervisor agent

def supervisor(state: TeamState) -> dict:
    done = state.get("done", [])
    message = state.get("message", "").strip()

    if "approved" in state:
        nxt = "FINISH"
        why = "Order already handled"

    elif state.get("order") and "operations" not in done:
        nxt = "operations"
        why = "Complete order needs owner approval"

    # Check whether an agent has already completed its task.
    elif "marketing" in done or "sales" in done:
        nxt = "FINISH"
        why = "Agent already completed its task"

    elif message.lower().startswith("owner:"):
        nxt = "marketing"
        why = "Owner marketing request"

    else:
        nxt = "sales"
        why = "Customer enquiry or order"

    log.info("Supervisor -> %s (%s)", nxt, why)
    return {"next": nxt}



# Routing function
def route(state: TeamState) -> str:
    return state["next"]


# Owner approval routing
def after_approval(state: TeamState) -> str:

    if state.get("approved", False):
        return "operations"

    return "decline"


# Create LangGraph workflow
builder = StateGraph(TeamState)


# Register agents
for name, fn in [
    ("supervisor", supervisor),
    ("sales", sales),
    ("marketing", marketing),
    ("owner_approval", owner_approval),
    ("operations", operations),
    ("decline", decline)
]:
    builder.add_node(name, fn)


# Starting point
builder.add_edge(START, "supervisor")


# Supervisor routing
builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "operations": "owner_approval",
        "FINISH": END
    }
)


# Owner approval routing
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)


# Agents report back to supervisor
for name in ["sales", "marketing", "operations", "decline"]:
    builder.add_edge(name, "supervisor")


# Compile the graph
graph = builder.compile(
    checkpointer=InMemorySaver()
)


log.info("Sweet Crumbs LangGraph workflow compiled successfully")
