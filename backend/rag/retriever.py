import chromadb
from embedding_service import generate_embeddings


client = chromadb.PersistentClient(
    path="chroma_db"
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

if __name__ == "__main__":

    print("EduPilot Vector Search Ready!")

    while True:

        query = input("\nEnter your question: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        results = retrieve_documents(query)

        documents = results["documents"][0]

        metadatas = results["metadatas"][0]

        distances = results["distances"][0]

        for index, document in enumerate(documents):

            similarity = 1 - distances[index]

            print("\n--------------------------")

            print("Rank:", index + 1)

            print("Distance:", round(distances[index], 4))

            print("Similarity:", round(similarity, 4))

            print("Metadata:", metadatas[index])

            print("Text:", document)