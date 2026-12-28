from document_loader import load_pdf
from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_langchain_chunks(pages, source):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=40
    )

    all_chunks = []

    for page in pages:

        chunks = splitter.create_documents(
            texts=[page["text"]],
            metadatas=[{
                "source": source,
                "page": page["page"]
            }]
        )

        for index, chunk in enumerate(chunks, start=1):

            chunk.metadata["chunk_id"] = index

            all_chunks.append(chunk)

    return all_chunks

if __name__ == "__main__":

    pages = load_pdf("knowledge_base/EduPilot_Courses.pdf")

    chunks = create_langchain_chunks(
        pages,
        "EduPilot_Courses.pdf"
    )

    print(f"Total Chunks: {len(chunks)}")

    for chunk in chunks:

        print("\n--------------------------")

        print("Metadata:", chunk.metadata)

        print("Text:", chunk.page_content)

        print("Length:", len(chunk.page_content))