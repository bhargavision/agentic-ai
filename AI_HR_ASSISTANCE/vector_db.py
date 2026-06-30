import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
 
documents=[]
for file in os.listdir("AI_HR_ASSISTANCE/documents"):
    path=os.path.join("AI_HR_ASSISTANCE/documents",file)
    loader=TextLoader(path)
    docs=loader.load()
    documents.extend(docs)
print(f"loaded {len(documents)} Documents")

splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks=splitter.split_documents(
    documents
)
print(f"Created {len(chunks)} chunks")

embeddings=OllamaEmbeddings(
    model="gemma3:4b" #mam used nomic-embed-text
)


vector_db=FAISS.from_documents(
    chunks,embeddings
)
vector_db.save_local(
    "hr_vector_db"
)
print("DB Created")