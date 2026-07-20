from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
from langchain_chroma import Chroma

from config import GOOGLE_API_KEY


def ask_pdf(question: str):
    """
    Search the uploaded PDF and answer the question.
    """

    # Gemini Chat Model
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.3,
    )

    # Gemini Embedding Model
    embedding = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=GOOGLE_API_KEY,
    )

    # Load existing Chroma database
    vectordb = Chroma(
        persist_directory="chroma_db",
        embedding_function=embedding,
    )

    # Retrieve relevant chunks
    docs = vectordb.similarity_search(question, k=3)

    if not docs:
        return "No relevant information was found in the uploaded PDF."

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a helpful assistant.

Answer ONLY using the context below.
If the answer is not present in the context, say:
"I couldn't find that information in the uploaded PDF."

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content