import os
from rag.chunking import chunk_text
from rag.embeddings import embed_text
from rag.vector_store import VectorStore
from rag.utils import url_to_id

def build_or_load_store(url, content):

    store_id = url_to_id(url)
    base_path = f"data/vector_indexes/{store_id}"

    store = VectorStore()

    # If index already exists, load it
    if os.path.exists(f"{base_path}.index"):
        store.load(base_path)
        return store

    # Otherwise build new
    chunks = chunk_text(content)
    embeddings = [embed_text(chunk) for chunk in chunks]

    dimension = len(embeddings[0])
    store = VectorStore(dimension)
    store.add(embeddings, chunks)

    store.save(base_path)

    return store