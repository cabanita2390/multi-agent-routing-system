from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


def evaluate_response(question: str, answer: str) -> dict:
    """
    Uses an LLM to evaluate the quality of a RAG response.
    Returns scores from 1–10.
    """

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are an evaluator that scores answers to user questions. "
         "Score the answer from 1 to 10 on the following criteria: "
         "relevance, accuracy, completeness. "
         "Return ONLY a JSON object with those fields."),

        ("human",
         "Question: {question}\n\nAnswer: {answer}")
    ])

    chain = prompt | llm

    result = chain.invoke({
        "question": question,
        "answer": answer
    })

    text = result.content

    try:
        import json
        return json.loads(text)
    except Exception:
        return {
            "relevance": 0,
            "accuracy": 0,
            "completeness": 0
        }