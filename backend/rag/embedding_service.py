import numpy as np

from sentence_transformers import SentenceTransformer


model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(texts):

    embeddings = model.encode(texts)

    return embeddings

def cosine_similarity(vector_a, vector_b):

    dot_product = np.dot(vector_a, vector_b)

    magnitude_a = np.linalg.norm(vector_a)

    magnitude_b = np.linalg.norm(vector_b)

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Cannot compare zero vectors")

    similarity = dot_product / (magnitude_a * magnitude_b)

    return similarity

if __name__ == "__main__":

    sentences = [
        "Python course fee is 6000 rupees.",
        "How much does the Python course cost?",
        "I love playing cricket."
    ]

    embeddings = generate_embeddings(sentences)

    similarity_1 = cosine_similarity(
        embeddings[0],
        embeddings[1]
    )

    similarity_2 = cosine_similarity(
        embeddings[0],
        embeddings[2]
    )

    print("Sentence 1 vs Sentence 2:",
          round(float(similarity_1), 4))

    print("Sentence 1 vs Sentence 3:",
          round(float(similarity_2), 4))