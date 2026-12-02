# 🍰 Sweet Crumbs Home Bakery – Multi-Agent AI Telegram Bot

An AI-powered Telegram chatbot for **Sweet Crumbs Home Bakery**, built using LangGraph and LangChain. The system uses multiple specialized AI agents to handle customer enquiries, cake orders, marketing requests, and order processing, with owner approval before an order is confirmed.

## 📌 Project Overview

Sweet Crumbs is a multi-agent AI assistant designed to simplify bakery operations through Telegram.

Instead of using one AI agent for every task, the system follows a supervisor-based architecture. A Supervisor Agent analyzes incoming messages and routes them to the appropriate specialized agent.

For customer orders, the system collects the required details, calculates the order total, and requests approval from the bakery owner before processing the order.

## ✨ Key Features

- **Customer Support:** Answers customer questions about bakery products, prices, and availability.
- **Order Management:** Collects customer name, cake item, quantity, pickup date, and eggless preference.
- **Automatic Price Calculation:** Calculates the total order amount using the bakery menu.
- **Owner Approval:** Sends an order approval request to the owner through Telegram.
- **Marketing Assistance:** Generates promotional content and Instagram post drafts.
- **Order Processing:** Saves approved orders to Google Sheets.
- **Email Notifications:** Sends invoice details through email after order approval.
- **Telegram Integration:** Provides an interactive interface for customers and the bakery owner.

## 🏗️ Multi-Agent Architecture

The project consists of a Supervisor and five specialized agents.

| Agent | Responsibility |
|---|---|
| Supervisor | Routes requests to the appropriate agent. |
| Sales Agent | Handles customer enquiries and collects order details. |
| Marketing Agent | Generates promotional content and social media posts. |
| Owner Approval Agent | Requests the owner's approval or rejection of an order. |
| Operations Agent | Saves approved orders and sends invoice emails. |
| Decline Agent | Handles orders rejected by the owner. |

## 🔄 Workflow

### 1. Customer Enquiry
The customer sends a message through Telegram. The Supervisor routes the request to the Sales Agent.

### 2. Order Collection
The Sales Agent collects the following details:

- Customer name
- Cake item
- Quantity
- Pickup date
- Eggless preference

### 3. Order Validation
The order checker verifies whether all required details are available. The system calculates the total price using the bakery menu.

### 4. Owner Approval
Once the order is complete, the Owner Approval Agent pauses the workflow and sends an approval request to the owner through Telegram.

The owner can choose:
- **Approve:** Proceed with order processing.
- **Decline:** Stop the order processing workflow.

### 5. Order Processing
If approved, the Operations Agent:
- Saves the order to Google Sheets.
- Generates invoice details.
- Sends an invoice email to the bakery owner.

If declined, the Decline Agent sends an appropriate response.

### 6. Marketing Requests
The bakery owner can explicitly send messages prefixed with `Owner:` to request promotional content. These requests are routed to the Marketing Agent.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **LangChain** – Agent creation and LLM integration.
- **LangGraph** – Multi-agent orchestration and workflow management.
- **Groq LLM** – Language model inference.
- **Telegram Bot API** – Customer and owner interaction.
- **Pydantic** – Structured data validation.
- **Google Sheets** – Order storage.
- **Email Integration** – Invoice notifications.
- **python-dotenv** – Environment variable management.

## 📂 Project Structure

```text
ai-first-class/
│
├── bot.py              # Telegram bot interface
├── team.py             # LangGraph workflow and supervisor
├── agents.py           # Specialized AI agents
├── tools.py            # LLM setup and external tools
├── .env                # Environment variables (private)
├── credentials.json    # Google service account credentials (private)
├── team.log            # Application logs
└── README.md           # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd ai-first-class
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

If the project contains a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

Otherwise, install the packages required by the project imports and integrations.

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the required configuration values using the variable names expected by `tools.py` and `bot.py`.

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
OWNER_CHAT_ID=your_telegram_chat_id
OWNER_EMAIL=your_owner_email
```

Also configure the Groq API key and any other credentials required by `tools.py`.

**Important:** Never upload API keys, bot tokens, email credentials, or Google service account credentials to GitHub.

### 6. Configure Google Sheets

Set up Google Sheets access using the service account credentials required by your `tools.py` implementation.

Keep the credentials file private and ensure the service account has the necessary access to the target spreadsheet.

### 7. Run the Telegram Bot

```bash
python bot.py
```

Once the application starts successfully, open your Telegram bot and send:

```text
/start
```

## 🧪 Example Interactions

### Customer Order

**Customer:**
```text
Hi, my name is Jahnavi. I want to order
2 eggless cupcakes for Saturday.
```

**Expected workflow:**

1. Sales Agent extracts the order details.
2. Order checker validates the information.
3. Supervisor routes the completed order for owner approval.
4. Owner receives Approve and Decline buttons.
5. If approved, the order is saved and an invoice email is sent.

### Marketing Request

**Owner:**
```text
Owner: Write an Instagram post for our
chocolate cupcakes.
```

**Expected response:**

The Marketing Agent generates a promotional post for the owner's review.

## 🔐 Security Considerations

- Store sensitive credentials in `.env` files.
- Keep `credentials.json` private.
- Add sensitive files to `.gitignore`.
- Restrict order approval actions to the authorized owner.
- Never expose API keys or Telegram bot tokens in source code.

## 🚀 Future Enhancements

- Persistent conversation memory for multi-message customer orders.
- Interactive product catalogue with images.
- Order status tracking.
- Automated pickup reminders.
- Customer order history.
- Improved error handling and monitoring.
- Persistent LangGraph checkpoint storage.


*Sweet Crumbs Home Bakery – Making bakery interactions smarter with Multi-Agent AI.* 🍰
