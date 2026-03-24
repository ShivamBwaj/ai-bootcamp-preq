from fastapi import FastAPI,HTTPException,Request
from pydantic import BaseModel

from groq import Groq
from google import genai

from api.core.config import config

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger=logging.getLogger(__name__)


def run_llm(provider,model_name,messages,max_tokens=500):

    if provider == "groq":
        groq_client = Groq(api_key=config.GROQ_API_KEY)
        response = groq_client.chat.completions.create(
            model=model_name,
            messages=messages,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    elif provider == "gemini":
        gemini_api_key = config.gemini_api_key
        if not gemini_api_key:
            raise ValueError("Missing Gemini API key. Set GEMINI_API_KEY or GOOGLE_API_KEY in .env.")
        gemini_client = genai.Client(api_key=gemini_api_key)
        response = gemini_client.models.generate_content(
            model=model_name,
            contents=[message["content"] for message in messages ]
        )
        # Gemini responses can include structured parts; normalize to plain text.
        return response.text or ""
    else:
        raise ValueError(f"Invalid provider: {provider}")


class ChatRequest(BaseModel):
    provider: str
    model_name: str
    messages: list[dict]

class ChatResponse(BaseModel):
    message: str

app=FastAPI()

@app.post("/chat")
def chat(
    request: Request,
    payload: ChatRequest
) -> ChatResponse:
    result=run_llm(payload.provider,payload.model_name,payload.messages)
    return ChatResponse(message=result)