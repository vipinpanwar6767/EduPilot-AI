from pypdf import PdfReader


def load_pdf(file_path):

    reader = PdfReader(file_path)

    pages = []

    for number, page in enumerate(reader.pages, start=1):

        text = (page.extract_text() or "").strip()

        pages.append({
            "page": number,
            "text": text
        })

    return pages


if __name__ == "__main__":

    file_path = "knowledge_base/EduPilot_Courses.pdf"

    pages = load_pdf(file_path)

    print(f"Pages loaded: {len(pages)}")

    for page in pages:
        print(f"\nPage {page['page']}")
        print(page["text"][:120])