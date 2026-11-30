from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Hybrid RAG Assistant API", version="0.1.0")

class DocumentInput(BaseModel):
    title: str
    content: str

@app.get("/")
def health_check():
    return {"status": "online", "message": "Day 1 API is running"}

@app.post("/analyze")
def analyze_document(doc: DocumentInput):
    words = doc.content.split()
    return {
        "title": doc.title,
        "word_count": len(words),
        "preview": " ".join(words[:15]) + ("..." if len(words) > 15 else "")
    }

