
import os
from uuid import uuid4
import asyncio
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=api_key) if api_key else None

# Create FastAPI application
app = FastAPI(title="ContextMate")

# Temporary conversation storage
conversations = {}
MAX_HISTORY_MESSAGES = 10

# Request structure
class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


# Home endpoint
@app.get("/")
def home():
    return {"message": "ContextMate backend is running!"}


# Chat endpoint

@app.post("/chat")
async def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    if client is None:
        raise HTTPException(
            status_code=500,
            detail="Gemini API key is missing"
        )

    conversation_id = request.conversation_id or str(uuid4())

    history = conversations.get(conversation_id, [])

    # Keep latest 10 previous messages
    history = history[-MAX_HISTORY_MESSAGES:]
    
    # Current user message
    current_message = types.Content(
        role="user",
        parts=[types.Part.from_text(text=request.message)]
    )

    updated_history = history + [current_message]

    print("Previous history messages:", len(history))


    try:
        response = await asyncio.wait_for(
            client.aio.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=updated_history,
                config={
                    "system_instruction": (
                        "You are ContextMate, a friendly and helpful AI assistant. "
                        "Explain things clearly using simple language."
                    )
                }
            ),
            timeout=30
        )

        assistant_reply = response.text

        if not assistant_reply:
            raise HTTPException(
                status_code=502,
                detail="Gemini returned an empty response."
            )

        assistant_message = types.Content(
            role="model",
            parts=[types.Part.from_text(text=assistant_reply)]
        )

        conversations[conversation_id] = (
            updated_history + [assistant_message]
        )[-MAX_HISTORY_MESSAGES:]

        return {
            "conversation_id": conversation_id,
            "reply": assistant_reply
        }

    except HTTPException:
        raise

    except asyncio.TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="AI service timed out. Please try again."
        )

    except Exception as e:
        print("Gemini Error:", repr(e))
        raise HTTPException(
            status_code=502,
            detail="Gemini request failed. Please try again."
        )
