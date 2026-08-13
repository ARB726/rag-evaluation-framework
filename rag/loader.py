from langchain_community.document_loaders import PyPDFLoader
import os

def load_pdf(filepath: str) -> list:
    if not os.path.exists(filepath):
        raise FileNotFoundError("File not found")
    
    loader = PyPDFLoader(filepath)
    return loader.load()


if __name__ == "__main__":
    pdf_path = r"C:\Users\User\Downloads\Cover_Letter_ABDUL RAZIQ_Associate Software Engineer intern.pdf"
    try:
        documents = load_pdf(pdf_path)
        print(f"Loaded {len(documents)} documents from {pdf_path}")
        print(f"Loaded {len(documents)} pages")
        print(documents[0].page_content[:200])  # first 200 chars
        print(documents[0].metadata)
    except FileNotFoundError as e:
        print(e)
    # print(f"Loaded {len(documents)} pages")
    # print(documents[0].page_content[:200])  # first 200 chars
    # print(documents[0].metadata)