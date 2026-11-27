
import os
from dotenv import load_dotenv

load_dotenv()

# Set Hugging Face cache before importing the model
os.environ["HF_HOME"] = os.getenv(
    "HF_HOME",
    os.path.expanduser("~/huggingface_cache")
)

from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(self):
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def chunk_text(self, text, chunk_size=700, overlap=100):
        chunks = []

        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            start += chunk_size - overlap

        return chunks

    def create_embeddings(self, texts):
        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
