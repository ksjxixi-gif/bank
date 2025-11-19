import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import os
from pathlib import Path

# Define paths relative to this file's location to make them robust
# This file is in /app/ml-service/scripts/
# The service root is /app/ml-service/
SCRIPT_ROOT = Path(__file__).parent
SERVICE_ROOT = SCRIPT_ROOT.parent
DATASET_PATH = SERVICE_ROOT.parent / "dataset/faq_small.json"
MODELS_DIR = SERVICE_ROOT / "app/models"
INDEX_PATH = MODELS_DIR / "faiss_index.bin"
ID_MAPPING_PATH = MODELS_DIR / "id_mapping.json"


def build_embeddings():
    """
    Builds a FAISS index from the dataset.
    """
    print("Loading dataset...")
    with open(DATASET_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    questions = [item["question"] for item in data if "question" in item]
    ids = [item["id"] for item in data if "question" in item]

    print("Loading sentence transformer model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Encoding questions to embeddings...")
    embeddings = model.encode(questions, convert_to_tensor=False)

    # Normalize embeddings for cosine similarity search
    faiss.normalize_L2(embeddings)

    d = embeddings.shape[1]
    index = faiss.IndexFlatIP(d)  # Using Inner Product for similarity
    index = faiss.IndexIDMap(index)

    print("Adding embeddings to FAISS index...")
    index.add_with_ids(embeddings.astype('float32'), np.array(range(len(ids))))

    # Create directory for index if it doesn't exist
    if not os.path.exists(MODELS_DIR):
        os.makedirs(MODELS_DIR)

    print("Saving FAISS index and ID mapping...")
    faiss.write_index(index, str(INDEX_PATH))

    with open(ID_MAPPING_PATH, "w") as f:
        json.dump(ids, f)

    print("Embeddings built and saved successfully.")

if __name__ == "__main__":
    build_embeddings()
