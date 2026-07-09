# Build a RAG chatbot system using any open-source LLM and vector database of your choice. 
# The chatbot should take your own resume as the knowledge base and accurately respond to queries such as 
# "What frameworks are you familiar with?" and other similar questions derived from your resume content.

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from vector_store import get_retriever

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

retriever = get_retriever()

response = llm.invoke("Say hello")

print(response.content)
