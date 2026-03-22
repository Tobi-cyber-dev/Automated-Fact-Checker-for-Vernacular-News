from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from app.db.loader import load_facts

class FaissIndex:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.facts = load_facts()
        
        self.sentences = [f["claim"] for f in self.facts]
        self.embeddings = self.model.encode(self.sentences)

        dim = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(self.embeddings))

    def search(self, query):
        query_vec = self.model.encode([query])
        D, I = self.index.search(np.array(query_vec), k=1)

        idx = I[0][0]
        return {
            "claim": self.facts[idx]["claim"],
            "label": self.facts[idx]["label"],
            "score": float(D[0][0])
        }

faiss_index = FaissIndex()