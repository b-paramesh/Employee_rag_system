import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


@st.cache_resource
def load_retriever():
    """Load embeddings and FAISS db once, then cache."""
    from langchain_huggingface import HuggingFaceEmbeddings
    from langchain_community.vectorstores import FAISS

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db = FAISS.load_local(
        os.path.join(base_dir, "employee_faiss"),
        embeddings,
        allow_dangerous_deserialization=True
    )
    return db.as_retriever(search_kwargs={"k": 3})


def ask_question(question):
    from langchain_groq import ChatGroq

    retriever = load_retriever()
    docs = retriever.invoke(question)

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""You are a helpful Employee Handbook Assistant. Answer the question based only on the provided context. If the answer is not in the context, say "I couldn't find that information in the employee handbook."

Context:
{context}

Question:
{question}

Answer:"""

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3,
    )

    response = llm.invoke(prompt)
    return response.content