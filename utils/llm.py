import os

from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


def get_llm():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY tidak ditemukan. Pastikan file .env berisi "
            "GROQ_API_KEY=<api-key-anda> dan berada di root project."
        )

    return ChatGroq(
        model="llama-3.1-8b-instant",  # limit 131.072 token (gratis)
        groq_api_key=api_key,
        temperature=0.3
    )