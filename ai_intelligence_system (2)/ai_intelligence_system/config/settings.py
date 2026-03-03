import os
from crewai.llm import LLM
from dotenv import load_dotenv

load_dotenv()

def get_llm(model_name: str, temperature: float = 0.3):
    return LLM(
        model=f"gemini/{model_name}",
        api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=temperature
    )