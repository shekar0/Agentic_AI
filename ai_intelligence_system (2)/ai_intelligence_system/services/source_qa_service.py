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

    # DEBUG: Print result attributes
    print(f"\n=== DEBUG ===")
    print(f"Result type: {type(result)}")
    print(f"Result dir: {[attr for attr in dir(result) if not attr.startswith('_')]}")
    print(f"Result str: {str(result)[:200]}")
    
    # Extract the actual output string - try multiple approaches
    if hasattr(result, 'output'):
        output = result.output
        print(f"Using .output: {output[:100] if output else 'None'}")
    elif hasattr(result, 'raw'):
        output = result.raw
        print(f"Using .raw: {output[:100] if output else 'None'}")
    else:
        output = str(result)
        print(f"Using str(): {output[:100]}")

    output = output if output else "No response generated"
    print(f"Final output: {output[:200]}")
    print(f"=== END DEBUG ===\n")

    save_conversation(question, output)

    return output