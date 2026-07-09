from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import pypdf
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

def get_retriever():
    doc=pypdf.load("data/vaishnav_cv.pdf")
    
    chunking=RecursiveCharacterTextSplitter(
        chunks=1000,
        text_split=100
    )
    splitter.split(chunking)
    
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = Chroma(
    collection_name="test",
    embedding_function=embeddings,
    persist_directory="./chromadb"
    )

    print("Connected!")

