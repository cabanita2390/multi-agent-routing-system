from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone

from src.config import PINECONE_API_KEY, PINECONE_INDEX_NAME


def load_documents():
    """
    Loads documents from the data folders.
    """

    hr_docs = DirectoryLoader("data/hr_docs", glob="**/*.txt", loader_cls=TextLoader).load()
    tech_docs = DirectoryLoader("data/tech_docs", glob="**/*.txt", loader_cls=TextLoader).load()
    finance_docs = DirectoryLoader("data/finance_docs", glob="**/*.txt", loader_cls=TextLoader).load()

    for doc in hr_docs:
        doc.metadata["department"] = "HR"

    for doc in tech_docs:
        doc.metadata["department"] = "TECH"

    for doc in finance_docs:
        doc.metadata["department"] = "FINANCE"

    return hr_docs + tech_docs + finance_docs


def split_documents(documents):
    """
    Splits documents into chunks.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    return splitter.split_documents(documents)


def ingest():
    """
    Ingests documents into Pinecone.
    """

    documents = load_documents()
    chunks = split_documents(documents)

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    pc = Pinecone(api_key=PINECONE_API_KEY)
    index = pc.Index(PINECONE_INDEX_NAME)

    vectorstore = PineconeVectorStore(
        index=index,
        embedding=embeddings
    )

    vectorstore.add_documents(chunks)

    print(f"Ingested {len(chunks)} chunks into Pinecone.")


if __name__ == "__main__":
    ingest()