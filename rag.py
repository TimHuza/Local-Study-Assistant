from langchain_core.messages import SystemMessage, HumanMessage
from langchain_ollama import ChatOllama
from embeddings import vectorstore

llm = ChatOllama(model="llama3.1:8b")


def answer_question(question: str):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    retriever_docs = retriever.invoke(question)

    context = "\n".join([doc.page_content for doc in retriever_docs])

    response = llm.invoke([
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content=f"Answer the question using the context only:\n\n{context}\n\nQuestion: {question}")
    ])

    return response.content


print(answer_question("What is the capital of Canada?"))