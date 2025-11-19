import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import os
from pathlib import Path

# Define paths relative to this file's location to make them robust
# This file is in /app/ml-service/app/services/
# The service root is /app/ml-service/
SERVICE_ROOT = Path(__file__).parent.parent.parent
INDEX_PATH = SERVICE_ROOT / "app/models/faiss_index.bin"
ID_MAPPING_PATH = SERVICE_ROOT / "app/models/id_mapping.json"
DATASET_PATH = SERVICE_ROOT.parent / "dataset/faq_small.json"


class RAGService:
    def __init__(self):
        self.index_path = str(INDEX_PATH)
        self.id_mapping_path = str(ID_MAPPING_PATH)
        self.dataset_path = str(DATASET_PATH)

        if not os.path.exists(self.index_path):
            raise FileNotFoundError(
                f"FAISS index not found at {self.index_path}. Please run scripts/build_embeddings.py from the 'ml-service' directory first."
            )

        print("Loading FAISS index...")
        self.index = faiss.read_index(self.index_path)

        print("Loading ID mapping...")
        with open(self.id_mapping_path, "r") as f:
            self.id_mapping = json.load(f)

        print("Loading dataset for content retrieval...")
        with open(self.dataset_path, "r", encoding="utf-8") as f:
            self.dataset = {item['id']: item for item in json.load(f)}

        print("Loading sentence transformer model...")
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        print("RAGService initialized.")

    def search(self, query: str, k: int = 3):
        """
        Searches the FAISS index for the most relevant documents.
        """
        print(f"Searching for query: '{query}'")
        query_embedding = self.model.encode([query])
        faiss.normalize_L2(query_embedding)

        distances, indices = self.index.search(query_embedding.astype('float32'), k)

        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1:
                original_id = self.id_mapping[idx]
                doc = self.dataset.get(original_id)
                if doc:
                    results.append({
                        "id": original_id,
                        "title": doc.get("question", ""),
                        "score": float(distances[0][i])
                    })

        print(f"Found {len(results)} results.")
        return results

    def get_document_content(self, doc_id: str):
        """
        Retrieves the full content of a document by its ID.
        """
        return self.dataset.get(doc_id)

# Singleton instance
rag_service = RAGService()
