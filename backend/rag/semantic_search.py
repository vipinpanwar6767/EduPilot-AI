from document_loader import load_pdf

from langchain_splitter import create_langchain_chunks

from embedding_service import (
    generate_embeddings,
    cosine_similarity
)


def prepare_documents():

    pages = load_pdf("knowledge_base/EduPilot_Courses.pdf")

    chunks = create_langchain_chunks(
        pages,
        "EduPilot_Courses.pdf"
    )

    texts = [
        chunk.page_content
        for chunk in chunks
    ]

    embeddings = generate_embeddings(texts)

    return chunks, embeddings

def semantic_search(query, chunks, embeddings, top_k=3):

    query_embedding = generate_embeddings([query])[0]

    results = []

    for index, embedding in enumerate(embeddings):

        score = cosine_similarity(
            query_embedding,
            embedding
        )

        result = {
            "text": chunks[index].page_content,
            "metadata": chunks[index].metadata,
            "score": float(score)
        }

        results.append(result)

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]

if __name__ == "__main__":

    chunks, embeddings = prepare_documents()

    print("Documents prepared successfully!")

    while True:

        query = input("\nEnter your question: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        results = semantic_search(
            query,
            chunks,
            embeddings
        )

        for rank, result in enumerate(results, start=1):

            print("\n------------------------")

            print("Rank:", rank)

            print("Similarity Score:",
                  round(result["score"], 4))

            print("Metadata:", result["metadata"])

            print("Text:", result["text"])