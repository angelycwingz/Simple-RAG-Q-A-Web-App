import os

from fastapi import FastAPI, File, UploadFile, HTTPException
from .schemas import UploadDocResponse, AskQuestionRequest, AskQuestionResponse
from .retriever import chunk_document, simple_retrieve

app = FastAPI(title="Simple RAG Document Q&A API")

DOCS_DIR = "docs"
os.makedirs(DOCS_DIR, exist_ok=True)

# Store document chunks in memory for simplicity (not for production use!)
chunks_db = {}

@app.post("/upload_doc", response_model=UploadDocResponse)
async def upload_doc(file: UploadFile = File(...)):
    filename = file.filename
    if not filename.endswith(".txt") and not filename.endswith(".md"):
        raise HTTPException(status_code=400, detail="Only .txt and .md files are allowed")
    
    path = os.path.join(DOCS_DIR, filename)
    contents = await file.read()
    text = contents.decode("utf-8")

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Chunk and store in memory
    chunks_db[filename] = chunk_document(text)
    return UploadDocResponse(status="success", filename=filename)

@app.post("/ask_question", response_model=AskQuestionResponse)
async def ask_question(request: AskQuestionRequest):
    filename = request.filename
    question = request.question

    if filename not in chunks_db:
        # Try loading from disk if not present in memory (optional fallback)
        path = os.path.join(DOCS_DIR, filename)
        if not os.path.isfilepath(path):
            raise HTTPException(status_code=404, detail="Document not found")
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
            chunks_db[filename] = chunk_document(text)

    chunks = chunks_db[filename]
    context = simple_retrieve(question, chunks)
    answer = "Here's what I found: \n\n" + context if context else "No relevant answer found."

    return AskQuestionResponse(answer=answer, context=context)
