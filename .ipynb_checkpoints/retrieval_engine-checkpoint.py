from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_retrieve(anchor_sentence, sentences, top_k=5):

    # Extract text from sentence objects
    texts = [s["text"] for s in sentences]

    # Convert sentences to embeddings
    sentence_embeddings = model.encode(texts)

    # Convert anchor sentence to embedding
    anchor_embedding = model.encode([anchor_sentence])[0]

    # Compute cosine similarity
    similarities = cosine_similarity(
        [anchor_embedding], sentence_embeddings
    )[0]

    # Get indices of top-k similar sentences
    top_indices = np.argsort(similarities)[-top_k:][::-1]

    # Retrieve those sentences
    context = [texts[i] for i in top_indices]

    return context