from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from loader import chunks

embeddings = OllamaEmbeddings(model="nomic-embed-text")

vectorstore = FAISS.from_documents(chunks, embedding=embeddings)

vectorstore.save_local("embeddings")