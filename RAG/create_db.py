from langchain_mistralai import MistralAIEmbeddings
from langchain_community.vectorstores import Chroma
from core.summarize import get_summary

embedding_model=MistralAIEmbeddings(model="mistral-embed")

def create_vector_db(transcript:str):

    vector_store=Chroma.from_texts(
        texts=[transcript],
        embedding=embedding_model,
        persist_directory="chroma-db"
    )

    return vector_store