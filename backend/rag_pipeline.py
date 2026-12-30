from rag.retriever import (
    retrieve_documents,
    retrieve_page_chunks
)
from services.llm_service import generate_response
from prompts.rag_prompt import RAG_SYSTEM_PROMPT
from rag.retriever import retrieve_documents


def build_context(results):

    if not results["metadatas"] or not results["metadatas"][0]:
        return ""

    best_match = results["metadatas"][0][0]

    source = best_match["source"]
    page = best_match["page"]

    page_chunks = retrieve_page_chunks(source, page)

    if not page_chunks:
        return ""

    combined_text = "\n\n".join(
        chunk["text"] for chunk in page_chunks
    )

    context = f"""
[Source 1]
Document: {source}
Page: {page}

Content:
{combined_text}
"""

    return context
def generate_rag_response(query):

    results = retrieve_documents(query, top_k=1)

    context = build_context(results)

    if not context:
        return "I could not find this information in the available documents."

    prompt = f"""
Retrieved Context:
{context}

User Question:
{query}
"""

    answer = generate_response(
        prompt,
        system_prompt=RAG_SYSTEM_PROMPT
    )

    return answer

if __name__ == "__main__":

    print("EduPilot RAG Assistant Ready!")

    while True:

        query = input("\nYou: ").strip()

        if query.lower() == "exit":
            print("Goodbye!")
            break

        if not query:
            continue

        try:
            answer = generate_rag_response(query)

            print(f"\nEduPilot AI: {answer}")

        except Exception as error:
            print("Something went wrong.")
            print("Error:", type(error).__name__)