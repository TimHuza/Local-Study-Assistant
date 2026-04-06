# 📚 Local Study Assistant (Offline RAG Chatbot)

## 🚀 Overview

The **Local Study Assistant** is an offline AI-powered chatbot that answers questions based on your own study materials (PDFs, notes, textbooks).

It uses **Retrieval-Augmented Generation (RAG)** to:

* Load and process local documents
* Convert them into embeddings
* Retrieve relevant content
* Generate accurate answers using a local LLM

✅ Fully offline

✅ Private (no data sent to external APIs)

✅ Ideal for studying and exam preparation

---

## 🧠 How It Works

The system follows a **RAG (Retrieval-Augmented Generation)** pipeline:

1. **Load Documents**

   * PDF files are loaded using `PyPDFLoader`

2. **Split into Chunks**

   * Documents are split into smaller pieces for better retrieval

3. **Create Embeddings**

   * Each chunk is converted into a vector using Ollama embeddings

4. **Store in Vector Database**

   * FAISS stores embeddings for fast similarity search

5. **Retrieve Relevant Chunks**

   * Based on a question, the system finds the most relevant text

6. **Generate Answer**

   * The LLM uses retrieved context to answer the question

---

## 📦 Installation

### 1️⃣ Install Python

Make sure you have **Python 3.10+** installed.

---

### 2️⃣ Install Ollama

Download and install Ollama:

👉 https://ollama.com

Then pull required models:

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text
```

---

### 3️⃣ Install Python Dependencies

Run:

If you use **`pip`** run this:
```bash
pip install langchain langchain-community langchain-core langchain-ollama faiss-cpu pypdf
```

If you use **`uv`** run this:
```bash
uv add langchain langchain-community langchain-core langchain-ollama faiss-cpu pypdf
```

### 4️⃣ Activate Virtual Environment

🪟 For Windows:
```bash
.\.venv\Scripts\activate
```

🐧💻 For Linux and macOS:
```bash
source .venv/bin/activate
```

---

## 📁 Project Structure

```bash
project/
│
├── data/
│   └── Canada.pdf
│
├── loader.py        # Loads and splits PDF into chunks
├── embeddings.py    # Creates embeddings and FAISS vectorstore
├── rag.py           # RAG pipeline (retrieval + LLM)
└── README.md
```

---

## 📄 File Explanations

### 🔹 `loader.py`

Loads and splits the PDF:

```python
loader = PyPDFLoader(pdf_path)
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(docs)
```

---

### 🔹 `embeddings.py`

Creates embeddings and stores them in FAISS:

```python
embeddings = OllamaEmbeddings(model="nomic-embed-text")

vectorstore = FAISS.from_documents(chunks, embedding=embeddings)

vectorstore.save_local("embeddings")
```

---

### 🔹 `rag.py`

Handles retrieval + answering:

```python
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
retriever_docs = retriever.invoke(question)

context = "\n".join([doc.page_content for doc in retriever_docs])

response = llm.invoke([
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content=f"Answer using context only:\n\n{context}\n\nQuestion: {question}")
])
```

---

## ▶️ How to Run

1. Make sure Ollama is running
2. Place your PDF inside `data/`
3. Virtual environment is activated
4. Change `pdf_path = "data/Canada.pdf"` in `loader.py` file to your PDF path
```py
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_path = "data/Canada.pdf" <--- Change this to your PDF path
loader = PyPDFLoader(pdf_path)

docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(docs)
```
5. Run:

```bash
python rag.py
```

---

## 🧪 Example

```text
Question:
What is the capital of Canada?

Answer:
Ottawa is the capital city of Canada.
```

---

## ⚙️ Configuration Tips

### 🔹 Adjust Chunk Size

```python
chunk_size=800
chunk_overlap=100
```

* Larger chunks → more context
* Smaller chunks → more precise retrieval

---

### 🔹 Improve Retrieval

```python
search_kwargs={"k": 3}
```

* Increase `k` for better context coverage

---

## 🔒 Offline Capability

This project runs entirely locally using:

* Ollama models
* FAISS vector database

No internet connection is required after setup.

---

## 🚀 Future Improvements

* Add chat memory (conversation history)
* Build a UI (Streamlit or web app)
* Support multiple PDFs
* Add source citations (show which page the answer came from)
* Optimize chunking & retrieval

---

## 🎯 Use Cases

* Studying for exams
* Personal knowledge base
* Offline AI tutor
* Research assistant

---

## 🏁 Conclusion

This project demonstrates a complete **offline RAG system** using:

* LangChain
* Ollama
* FAISS

It’s a strong foundation for building more advanced AI agents and assistants.