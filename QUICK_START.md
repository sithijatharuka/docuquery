# 🚀 QUICK START GUIDE - DocuQuery

## ✅ VERIFICATION STATUS
- ✅ All files exist
- ✅ All Python syntax valid  
- ✅ All imports compatible
- ✅ All fixes applied correctly

---

## 📋 STEP-BY-STEP SETUP (Windows)

### Step 1: Navigate to Project
```powershell
cd c:\Users\Sithija\Desktop\docuquery
```

### Step 2: Setup Environment Variable
```powershell
# Copy the template
copy .env.example .env

# Edit .env with your editor and add:
# OPENAI_API_KEY=sk-your-actual-key-here
```

### Step 3: Create Virtual Environment
```powershell
python -m venv venv
venv\Scripts\activate
```

### Step 4: Install Dependencies
```powershell
# Upgrade pip first
python -m pip install --upgrade pip

# Install packages (may take 5-10 minutes)
pip install -r requirements.txt

# If you get conflicts, try:
pip install -r requirements.txt --no-deps
pip install fastapi uvicorn pypdf sentence-transformers langchain langchain-community langchain-openai python-multipart python-dotenv streamlit
```

### Step 5: Verify Installation
```powershell
python verify.py
# Should show all ✅ checks
```

### Step 6: Run the Application

**Open TWO separate PowerShell terminals**

**Terminal 1 - Backend API:**
```powershell
cd c:\Users\Sithija\Desktop\docuquery
venv\Scripts\activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Terminal 2 - Streamlit Frontend:**
```powershell
cd c:\Users\Sithija\Desktop\docuquery
venv\Scripts\activate
streamlit run app.py
```

You should see:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

---

## 🌐 ACCESS THE APP

Open your browser and go to:
- **Frontend:** http://localhost:8501
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

---

## 📝 USING THE APPLICATION

1. **Upload PDF:**
   - Click "Upload a PDF" button
   - Select your PDF file
   - Wait for "PDF processed!" message

2. **Ask Questions:**
   - Type your question about the PDF
   - Click "Ask"
   - Get AI-generated answer

3. **Check Logs:**
   - View `query_logs.jsonl` for all queries
   - See timestamps, questions, answers, and latency

---

## 🛠️ TROUBLESHOOTING

### Issue: "Connection refused" or "Cannot connect to localhost:8000"
**Solution:** Make sure Terminal 1 with backend is running. Press Ctrl+C and try again.

### Issue: "ModuleNotFoundError: No module named..."
**Solution:** 
```powershell
venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: "OPENAI_API_KEY not found"
**Solution:**
```powershell
# Make sure .env file exists and has your key:
type .env
# Should show: OPENAI_API_KEY=sk-xxxx
```

### Issue: "Port 8000 is already in use"
**Solution:**
```powershell
# Use a different port:
uvicorn main:app --reload --port 8001
# Then change localhost:8000 to localhost:8001
```

### Issue: Installation keeps failing
**Solution:** Use basic installation without version pinning:
```powershell
pip install fastapi uvicorn pypdf sentence-transformers
pip install langchain langchain-community langchain-openai
pip install python-multipart python-dotenv streamlit
```

---

## 🔄 RESTARTING THE APPLICATION

**To restart without losing data:**
```powershell
# Terminal 1: Press Ctrl+C (stops backend)
# Terminal 2: Press Ctrl+C (stops Streamlit)

# Then restart as shown in Step 6 above
```

---

## 📦 SYSTEM REQUIREMENTS

- Python 3.11+ (tested with 3.13.13)
- 4GB RAM minimum
- OpenAI API Key (free tier works)
- Ports 8000 and 8501 available

---

## ✨ KEY FIXES APPLIED

1. **LangChain Compatibility:** Changed `.run()` → `.invoke()` in main.py
2. **Chain Type:** Added `chain_type="stuff"` to rag_engine.py
3. **Dependencies:** Updated to compatible versions
4. **Environment Setup:** Added .env template
5. **Documentation:** Complete README and guides

---

## 🎯 EXPECTED OUTPUT

**When Everything Works:**
```
Terminal 1 (Backend):
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete

Terminal 2 (Frontend):
  You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501

Browser:
- Shows "📄 DocuQuery — Ask Your PDF" title
- File upload button works
- Question input field works
```

---

## 📞 SUPPORT

If you're still having issues:
1. Run `python verify.py` to check all files
2. Verify `python --version` (should be 3.11+)
3. Check `.env` file has `OPENAI_API_KEY` set
4. Look at terminal output for specific error messages
5. Try restarting both terminals

---

**✅ You're all set! Start with Step 2 above to get running!**
