from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from .document_loader import load_documents


def create_vector_store():

    docs = load_documents()

    embeddings = OpenAIEmbeddings()

    db = FAISS.from_documents(
        docs,
        embeddings
    )

    db.save_local("faiss_index")

    return db