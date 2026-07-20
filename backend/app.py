from fastapi import FastAPI, Request, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

import os
import shutil

# Existing modules
from chatbot import get_response
from rag.loader import load_pdf
from rag.vector_store import create_vector_store
from rag.rag_chat import ask_pdf

# AI Agent Router
from agent.router import route_query

app = FastAPI(title="OS3 AI Chatbot")

# Static files & Templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# -----------------------------
# Request Models
# -----------------------------

class ChatRequest(BaseModel):
    message: str


class QuestionRequest(BaseModel):
    question: str


# -----------------------------
# Home
# -----------------------------

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )
# -----------------------------
# Health Check
# -----------------------------

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# -----------------------------
# Gemini Chat
# -----------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    answer = get_response(request.message)

    return {
        "user": request.message,
        "assistant": answer
    }


# -----------------------------
# Upload PDF
# -----------------------------

@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    chunks = load_pdf(file_path)
    create_vector_store(chunks)

    return {
        "message": "PDF uploaded successfully."
    }


# -----------------------------
# Ask PDF
# -----------------------------

@app.post("/ask_pdf")
def ask_from_pdf(request: QuestionRequest):

    answer = ask_pdf(request.question)

    return {
        "question": request.question,
        "answer": answer
    }


# -----------------------------
# AI Agent
# -----------------------------

@app.post("/agent")
def ai_agent(request: ChatRequest):

    result = route_query(request.message)

    # Calculator
    if result["action"] == "calculator":

        return {
            "tool": result["tool"],
            "answer": result["answer"]
        }

    # PDF RAG
    elif result["action"] == "rag":

        answer = ask_pdf(request.message)

        return {
            "tool": result["tool"],
            "answer": answer
        }

    # Gemini Chat
    else:

        answer = get_response(request.message)

        return {
            "tool": result["tool"],
            "answer": answer
        }