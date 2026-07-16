# 📄 PDF RAG Chatbot using Ollama

A Retrieval-Augmented Generation (RAG) application that enables users to upload PDF documents and ask questions based on their content using a local Large Language Model (LLM) powered by Ollama.

## 🚀 Features

- Upload PDF documents
- Extract text from PDFs
- Split text into chunks
- Generate embeddings using Sentence Transformers
- Store embeddings in ChromaDB
- Perform semantic search
- Generate context-aware answers using Ollama (Llama 3)
- Simple and interactive Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain Community
- Ollama
- ChromaDB
- Sentence Transformers
- PyPDF
- HuggingFace Embeddings

---

## 📂 Project Structure

```text
PDF-RAG-Chatbot_Using_Ollama/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── temp/
├── chroma_db/
└── screenshots/
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/eliminator12343/PDF-RAG-Chatbot_Using_Ollama.git
cd PDF-RAG-Chatbot_Using_Ollama
```

### Create Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

Linux/macOS

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Install Ollama

Install Ollama from:

https://ollama.com

Download the model:

```bash
ollama pull llama3
```

Verify installation:

```bash
ollama run llama3
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser:

```
http://localhost:8501
```

---

## 🔄 Workflow

```text
PDF Upload
      │
      ▼
PDF Loader
      │
      ▼
Text Chunking
      │
      ▼
Embeddings
      │
      ▼
ChromaDB
      │
      ▼
Semantic Retrieval
      │
      ▼
Ollama (Llama 3)
      │
      ▼
Answer Generation
```

---

## 📚 Skills Demonstrated

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Embeddings
- Vector Databases
- Local LLM Integration
- Prompt Engineering
- Streamlit Development
- Python Backend Development

---

## 🔮 Future Enhancements

- Multi-PDF support
- Chat history
- Source page citations
- Better UI/UX
- Streaming responses
- Conversation memory

---

## 👨‍💻 Author

Nikhil

GitHub: https://github.com/eliminator12343

Project Repository: https://github.com/eliminator12343/PDF-RAG-Chatbot_Using_Ollama

---

## 📄 License

This project is licensed under the MIT License.
