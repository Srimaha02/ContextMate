# ContextMate – Multi-Turn AI Chatbot

ContextMate is a Python-based AI chatbot built using FastAPI and Google's Gemini API. It supports multi-turn conversations by maintaining conversation history and managing context through message truncation.

## Features

- **Gemini AI Integration:** Generates responses using Google's Gemini API.
- **Multi-Turn Conversations:** Maintains conversation history across multiple requests.
- **Conversation ID:** Uses unique conversation IDs to identify separate conversations.
- **Context Management:** Retains the latest 10 messages to manage conversation context.
- **Custom System Prompt:** Configures the chatbot's behaviour and response style.
- **Input Validation:** Rejects empty messages.
- **Error Handling:** Handles API failures and empty AI responses.
- **Timeout Handling:** Uses a 30-second timeout for AI requests.

## Tech Stack

- Python
- FastAPI
- Google Gemini API
- Google GenAI SDK
- Pydantic
- Uvicorn
- python-dotenv

## Project Structure

```text
ContextMate/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Srimaha02/ContextMate.git
cd ContextMate
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 6. Run the application

```bash
uvicorn main:app --reload
```

The backend runs at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Documentation

### POST /chat

Accepts a user message and an optional conversation ID.

**Request:**

```json
{
  "message": "Hello, ContextMate!",
  "conversation_id": null
}
```

**Response:**

```json
{
  "conversation_id": "generated-conversation-id",
  "reply": "Hello! How can I help you today?"
}
```

To continue an existing conversation, send the same `conversation_id` with the next request.

### GET /

Checks whether the backend is running.

## Error Handling

| Status Code | Description |
|---|---|
| 400 | Empty message |
| 500 | Missing Gemini API key |
| 502 | Gemini API failure or empty response |
| 504 | AI request timeout |

## Context Management

ContextMate maintains conversation history using a Python dictionary.

It retains the latest 10 stored messages for each conversation. Older messages are removed as new messages arrive, helping control the amount of conversation history sent to the model.

## Future Improvements

- Persistent conversation storage using a database
- Conversation summarization
- Frontend chat interface
- User authentication
- Advanced context management

