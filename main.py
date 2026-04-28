from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from rag_engine import load_pdf, build_vectorstore, create_chain
from monitor import log_query
import tempfile, os, time
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="DocuQuery API")

vectorstore = None
qa_chain = None

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global vectorstore, qa_chain

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(await file.read())
        path = f.name

    text = load_pdf(path)
    vectorstore = build_vectorstore(text)
    qa_chain = create_chain(vectorstore)

    os.unlink(path)
    return {"status": "ready"}

class Question(BaseModel):
    q: str

@app.post("/ask")
def ask(q: Question):
    if not qa_chain:
        return {"error": "Upload a PDF first"}

    start = time.time()
    answer = qa_chain.invoke({"query": q.q})
    latency = (time.time() - start) * 1000

    log_query(q.q, answer, latency)

    return {
        "answer": answer,
        "latency_ms": round(latency, 2)
    }