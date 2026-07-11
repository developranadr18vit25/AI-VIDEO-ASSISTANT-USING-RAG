from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
load_dotenv()
from create_db import create_vector_db
from langchain_community.vectorstores import Chroma
from langchain_mistralai import MistralAIEmbeddings
import os

embedding_model=MistralAIEmbeddings(model="mistral-embed")


def get_llm():
    return ChatMistralAI(model="mistral-small-latest")



def retrieve_db_data(user_query):

    db=vector_store=Chroma(
    persist_directory=os.path.join(os.path.dirname(os.path.dirname(__file__)), "chroma-db"),
    embedding_function=embedding_model
)

    retriever=db.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k":5,
            "fetch_k":20
        }
    )

    docs=retriever.invoke(user_query)

    retrieval_data="\n\n".join([doc.page_content for doc in docs])

    return retrieval_data

