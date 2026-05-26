import streamlit as st

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.vectorstores import Chroma

from langchain_community.llms import Ollama

import os



# Title
st.title("PDF Question Answering App")



# Create temp folder if not exists
if not os.path.exists("temp"):
    os.makedirs("temp")



# Upload PDF
uploaded_file = st.file_uploader(
    "Upload PDF",
    type="pdf"
)



if uploaded_file is not None:

    # Save uploaded PDF
    file_path = f"temp/{uploaded_file.name}"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())



    st.success("PDF Uploaded Successfully")



    # Load PDF
    loader = PyPDFLoader(file_path)

    documents = loader.load()



    st.write("Pages Loaded:", len(documents))



    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = text_splitter.split_documents(documents)



    st.write("Chunks Created:", len(docs))



    # Embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )



    # Create vector database
    vectorstore = Chroma.from_documents(
        docs,
        embeddings,
        persist_directory="chroma_db"
    )



    # Retriever
    retriever = vectorstore.as_retriever()



    # User question
    question = st.text_input(
        "Ask question from PDF"
    )



    if question:

        # Retrieve relevant chunks
        results = retriever.invoke(question)



        # Combine chunk texts
        context = "\n".join(
            [doc.page_content for doc in results]
        )



        # Load Ollama model
        llm = Ollama(model="llama3")



        # Manual prompt
        prompt = f"""
        You are a helpful AI assistant.

        Answer the question only from the given context.

        If answer is not in context, say:
        "Answer not found in PDF"

        Context:
        {context}

        Question:
        {question}
        """



        # Generate answer
        response = llm.invoke(prompt)



        # Show answer
        st.write("## Answer")

        st.write(response)