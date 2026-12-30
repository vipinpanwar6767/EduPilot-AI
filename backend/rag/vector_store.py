from semantic_search import prepare_documents
import chromadb
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "chroma_db"

client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


collection = client.get_or_create_collection(
    name="edupilot_courses",
    embedding_function=None,
    configuration={
        "hnsw": {
            "space": "cosine"
        }
    }
)

def store_documents(chunks, embeddings):

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:

        metadata = chunk.metadata

        source = metadata["source"]
        page = metadata["page"]
        chunk_id = metadata["chunk_id"]

        unique_id = f"{source}_p{page}_c{chunk_id}"

        ids.append(unique_id)

        documents.append(chunk.page_content)

        metadatas.append(metadata)

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print("Documents stored successfully!")

if __name__ == "__main__":

    print("Preparing documents...")

    chunks, embeddings = prepare_documents()

    print("Total Chunks:", len(chunks))

    print("Embedding Shape:", embeddings.shape)

    store_documents(chunks, embeddings)

    print("Collection Name:", collection.name)

    print("Total Stored Documents:", collection.count())