# DocuQuery — Ask Your PDF

A RAG (Retrieval Augmented Generation) application that lets you upload PDFs and ask questions about them using OpenAI's GPT-3.5-turbo.

## 📋 Project Structure

- **main.py** — FastAPI backend server (port 8000)
- **app.py** — Streamlit frontend
- **rag_engine.py** — PDF processing & RAG chain logic
- **monitor.py** — Query logging utility

## ⚙️ Prerequisites

- Python 3.11+
- OpenAI API Key (get from https://platform.openai.com/account/api-keys)

## 🚀 Installation & Setup

### Step 1: Clone/Navigate to Project
```bash
cd c:\Users\Sithija\Desktop\docuquery
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Setup Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-xxxxxxxxxxxx
```

## 📖 How to Run

### Option 1: Run Locally (Recommended for Development)

**Terminal 1 - Start FastAPI Backend:**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
Backend will be available at: `http://localhost:8000`

**Terminal 2 - Start Streamlit Frontend:**
```bash
streamlit run app.py
```
Frontend will open at: `http://localhost:8501`

### Option 2: Run with Docker

```bash
# Build the Docker image
docker build -t docuquery .

# Run the container
docker run -p 8000:8000 --env-file .env docuquery
```

Then open Streamlit separately in another terminal/container:
```bash
streamlit run app.py
```

## 📝 Usage

1. **Upload PDF**: Click "Upload a PDF" in the Streamlit app
2. **Wait for Processing**: The app will extract text and build embeddings
3. **Ask Questions**: Type your question and click "Ask"
4. **Get Answers**: The AI will answer based on the PDF content

## 📊 Query Logs

All queries are logged to `query_logs.jsonl` with:
- Timestamp
- Question asked
- Answer length
- Response latency (ms)

## 🔧 Troubleshooting

### Error: "Connection refused" or "Failed to connect to 0.0.0.0:8000"
- Make sure the FastAPI server is running in Terminal 1
- Check that port 8000 is not already in use

### Error: "OpenAI API key not found"
- Create `.env` file in the project root
- Add your OpenAI API key: `OPENAI_API_KEY=sk-xxxx`

### Error: "PDF parsing failed"
- Ensure the PDF file is valid and not corrupted
- Try a different PDF file

### Streamlit connection errors
- Make sure both backend and Streamlit are running
- Check firewall settings for port 8000 and 8501

## 📦 Tech Stack

- **FastAPI** — Web framework for backend API
- **Streamlit** — Frontend web app
- **LangChain** — RAG framework
- **FAISS** — Vector database for embeddings
- **HuggingFace Embeddings** — Sentence transformers
- **OpenAI GPT-3.5-turbo** — LLM for Q&A

## ✅ Fixed Issues

1. ✅ Updated `.run()` to `.invoke()` (LangChain 0.1.7 compatibility)
2. ✅ Added `chain_type="stuff"` parameter
3. ✅ Pinned all dependency versions
4. ✅ Added `.env.example` template
5. ✅ Created this comprehensive README

## 📄 License

MIT
