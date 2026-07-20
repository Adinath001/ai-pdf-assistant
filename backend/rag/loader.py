from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_pdf(pdf_path):
    """
    Load a PDF file and split it into smaller chunks.
    """

    # Read the PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # Split the text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    return chunks