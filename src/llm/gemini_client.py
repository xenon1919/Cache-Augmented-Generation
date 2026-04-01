from langchain_google_genai import ChatGoogleGenerativeAI
from src.config.settings import settings

def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-pro",
        google_api_key=settings.GOOGLE_API_KEY,
        temperature=0.3
    )