from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone

from src.config import PINECONE_API_KEY, PINECONE_INDEX_NAME


def get_vectorstore():
    """
    Connects to the Pinecone index and returns a LangChain vectorstore.
    """

    pc = Pinecone(api_key=PINECONE_API_KEY)

    index = pc.Index(PINECONE_INDEX_NAME)

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    vectorstore = PineconeVectorStore(
        index=index,
        embedding=embeddings
    )

    return vectorstore