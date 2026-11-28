import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load environment variables
load_dotenv()


def get_llm() -> ChatGroq:

    api_key = os.getenv("GROQ_API_KEY")

    model_name = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-120b"
    )

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing from the .env file"
        )

    llm = ChatGroq(
        model=model_name,
        temperature=0,
        max_retries=2,
    )

    return llm