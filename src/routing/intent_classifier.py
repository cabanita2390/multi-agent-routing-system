from pydantic import BaseModel
from typing import Literal
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from src.config import OPENAI_API_KEY

class IntentClassification(BaseModel):
    """
    Structured output for the intent classifier.
    """

    department: Literal["HR", "TECH", "FINANCE"]
    confidence: float
    reasoning: str


# LLM for classification
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=OPENAI_API_KEY
)

# Prompt for classification
prompt = ChatPromptTemplate.from_messages([
    ("system",
    "You are an AI system that classifies user questions into departments "
    "(HR, TECH, FINANCE). The user may ask questions in Spanish. "
    "Always write the reasoning in Spanish."),
    ("user", "{question}")
])


def classify_intent(question: str) -> IntentClassification:
    """
    Classifies the user's question and returns structured output.
    """

    structured_llm = llm.with_structured_output(IntentClassification)

    chain = prompt | structured_llm

    result = chain.invoke({"question": question})

    return result