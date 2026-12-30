from pathlib import Path
import chromadb
from .embedding_service import generate_embeddings


BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "chroma_db"

client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


collection = client.get_collection(
    name="edupilot_courses",
    embedding_function=None
)


def retrieve_documents(query, top_k=3):

    query_embedding = generate_embeddings([query])

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )

    return results

def retrieve_page_chunks(source, page):

    results = collection.get(
        where={
            "$and": [
                {"source": source},
                {"page": page}
            ]
        },
        include=["documents", "metadatas"]
    )

    page_chunks = []

    for document, metadata in zip(
        results["documents"],
        results["metadatas"]
    ):

        page_chunks.append({
            "text": document,
            "metadata": metadata
        })

    page_chunks.sort(
        key=lambda item: item["metadata"]["chunk_id"]
    )

    return page_chunks

if __name__ == "__main__":

    query = "Which course should I join if I want to learn SQL?"

    results = retrieve_documents(query)

    best_match = results["metadatas"][0][0]

    source = best_match["source"]

    page = best_match["page"]

    print("Best Matching Page:", page)

    page_chunks = retrieve_page_chunks(source, page)

    print("Total Retrieved Chunks:", len(page_chunks))

    for chunk in page_chunks:

        print("\n--------------------------")

        print("Metadata:", chunk["metadata"])

        print("Text:", chunk["text"])