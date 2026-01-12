# 📚 Multi-PDF Chatbot using LangChain & Vector Database

A semantic-search-powered chatbot that allows users to upload multiple PDF documents and ask natural language questions across all of them.  
The system retrieves relevant document chunks using vector similarity search and generates accurate answers using an LLM.

---

## 🚀 Features
- 📄 Upload multiple PDFs at once  
- 🔍 Semantic search using vector embeddings (not keyword-based)  
- 🤖 LLM-powered question answering  
- 🧠 Context-aware responses across all documents  
- 🖥️ Interactive Streamlit UI  
- 📦 Modular, scalable, and resume-ready  

---

## 🧠 System Architecture
PDF Documents
↓
Text Extraction (PyPDF)
↓
Chunking (RecursiveCharacterTextSplitter)
↓
Embeddings (OpenAIEmbeddings)
↓
Vector Store (FAISS)
↓
Similarity Search
↓
LLM (ChatOpenAI)
↓
Answer to User


---

## 🛠️ Tech Stack
- Language: Python  
- Framework: LangChain  
- Vector Database: FAISS  
- LLM: OpenAI (can be replaced with open-source models)  
- UI: Streamlit  
- PDF Parsing: PyPDF  

---

## 📁 Project Structure
multi_pdf_chatbot/
│
├── app.py # Streamlit application
├── ingest.py # PDF ingestion & vector creation
├── qa_chain.py # Retrieval-based QA chain
├── requirements.txt
├── vectorstore/ # Stored FAISS index
│
└── data/
└── uploaded_pdfs/ # User-uploaded PDFs


