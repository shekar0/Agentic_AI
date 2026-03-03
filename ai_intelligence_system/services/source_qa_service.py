from crewai import Crew
from agents.url_qa_agent import create_url_qa_agent
from tasks.url_qa_task import create_url_qa_task
from services.memory_service import save_conversation

from rag.intent_router import detect_intent
from rag.retriever import build_or_load_store
from rag.embeddings import embed_text


def answer_from_source(question: str, url: str, source_content: str, model_name: str):

    intent = detect_intent(question)

    # Load or build cached vector store
    store = build_or_load_store(url, source_content)

    if intent == "qa":
        query_embedding = embed_text(question)
        relevant_chunks = store.search(query_embedding, top_k=3)

    else:
        # For summary → use more chunks
        query_embedding = embed_text("summary of document")
        relevant_chunks = store.search(query_embedding, top_k=8)

    context_text = "\n\n".join(relevant_chunks)

    agent = create_url_qa_agent(model_name)
    task = create_url_qa_task(agent, question, context_text)

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()

    # Extract the actual output string
    output = str(result) if result else "No response generated"

    save_conversation(question, output)

    return output