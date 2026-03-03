import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini once
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def embed_text(text: str):

    response = genai.embed_content(
        model="gemini-embedding-001",
        content=text,
        task_type="retrieval_document"
    )

    return response["embedding"]