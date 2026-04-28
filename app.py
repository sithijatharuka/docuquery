import streamlit as st
import requests

st.title("📄 DocuQuery — Ask Your PDF")

uploaded = st.file_uploader("Upload a PDF", type="pdf")

if uploaded:
    res = requests.post(
        "http://localhost:8000/upload",
        files={"file": uploaded.getvalue()}
    )
    st.success("PDF processed!")

question = st.text_input("Ask a question")

if st.button("Ask") and question:
    res = requests.post(
        "http://localhost:8000/ask",
        json={"q": question}
    )

    st.write(res.json().get("answer", "Error"))