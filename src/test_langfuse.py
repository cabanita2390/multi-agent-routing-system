from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from src.observability.langfuse_config import langfuse_handler

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

response = llm.invoke(
    [HumanMessage(content="Hello")],
    config={"callbacks": [langfuse_handler]}
)

print(response.content)