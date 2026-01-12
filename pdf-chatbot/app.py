from dotenv import load_dotenv
load_dotenv()   

import streamlit as st
from ingest import ingest_pdfs
from qa_chain import load_qa_chain
import os

st.set_page_config(page_title="Multi PDF Chatbot")

st.title("📚 Multi-PDF Chatbot")

pdf_dir = "data/uploaded_pdfs"
os.makedirs(pdf_dir, exist_ok=True)

uploaded_files = st.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

if st.button("Process PDFs"):
    for pdf in uploaded_files:
        with open(os.path.join(pdf_dir, pdf.name), "wb") as f:
            f.write(pdf.read())
    ingest_pdfs(pdf_dir)
    st.success("PDFs processed and indexed!")

query = st.text_input("Ask a question:")

if query:
    qa = load_qa_chain()
    response = qa(query)
    st.write("### Answer")
    st.write(response["result"])
