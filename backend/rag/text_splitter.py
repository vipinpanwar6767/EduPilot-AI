from document_loader import load_pdf


def split_text(text, chunk_size=30, overlap=5):

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks

def create_chunks(pages, source):

    all_chunks = []

    for page in pages:

        chunks = split_text(page["text"])

        for index, chunk in enumerate(chunks, start=1):

            chunk_data = {
                "text": chunk,
                "metadata": {
                    "source": source,
                    "page": page["page"],
                    "chunk_id": index
                }
            }

            all_chunks.append(chunk_data)

    return all_chunks

if __name__ == "__main__":

    pages = load_pdf("knowledge_base/EduPilot_Courses.pdf")

    all_chunks = create_chunks(
        pages,
        "EduPilot_Courses.pdf"
    )

    print(f"Total Chunks: {len(all_chunks)}")

    for chunk in all_chunks:

        print("\n---------------------------")

        print("Metadata:", chunk["metadata"])

        print("Text:", chunk["text"])

if __name__ == "__main__":

    pages = load_pdf("knowledge_base/EduPilot_Courses.pdf")

    all_chunks = create_chunks(
        pages,
        "EduPilot_Courses.pdf"
    )

    print(f"Total Chunks: {len(all_chunks)}")

    for chunk in all_chunks:

        print("\n---------------------------")

        print("Metadata:", chunk["metadata"])

        print("Text:", chunk["text"])