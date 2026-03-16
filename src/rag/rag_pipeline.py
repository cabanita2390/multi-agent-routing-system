from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from src.rag.retriever_factory import get_vectorstore
from src.observability.langfuse_config import langfuse_handler


def run_rag_pipeline(query: str, department: str, system_prompt: str) -> str:
    """
    Generic RAG pipeline used by all domain agents.
    """

    vectorstore = get_vectorstore()

    retriever = vectorstore.as_retriever(
        search_kwargs={
            "k": 4,
            "filter": {"department": department}
        }
    )

    docs = retriever.invoke(query)

    # Observabilidad básica de retrieval
    retrieved_meta = [
        {
            "source": d.metadata.get("source"),
            "department": d.metadata.get("department")
        }
        for d in docs
    ]

    print("RAG DEBUG → retrieved_docs:", retrieved_meta)

    context = "\n\n".join([d.page_content for d in docs])

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "Pregunta: {question}\n\nContexto:\n{context}")
    ])

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "question": query,
            "context": context
        },
        config={"callbacks": [langfuse_handler]}
    )

    return response.content