import faiss
import numpy as np
import pickle
import os

class VectorStore:

    def __init__(self, dimension=None):
        self.index = None
        self.text_chunks = []
        self.dimension = dimension

        if dimension:
            self.index = faiss.IndexFlatL2(dimension)

    def add(self, embeddings, chunks):
        vectors = np.array(embeddings).astype("float32")
        self.index.add(vectors)
        self.text_chunks.extend(chunks)

    def search(self, query_embedding, top_k=3):
        query_vector = np.array([query_embedding]).astype("float32")
        distances, indices = self.index.search(query_vector, top_k)

        results = []
        for idx in indices[0]:
            if idx < len(self.text_chunks):
                results.append(self.text_chunks[idx])

        return results

    def save(self, base_path):
        os.makedirs("data/vector_indexes", exist_ok=True)

        faiss.write_index(self.index, f"{base_path}.index")

        with open(f"{base_path}.pkl", "wb") as f:
            pickle.dump(self.text_chunks, f)

    def load(self, base_path):
        self.index = faiss.read_index(f"{base_path}.index")

        with open(f"{base_path}.pkl", "rb") as f:
            self.text_chunks = pickle.load(f)