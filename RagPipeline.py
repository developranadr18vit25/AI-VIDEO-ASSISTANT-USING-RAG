from RAG.components import retrieve_db_data
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from RAG.components import get_llm
from langchain_core.output_parsers import StrOutputParser
from langchain.tools import tool


@tool
def execute_Rag():
    """This tool is used to fetch data from the vector database which has a data stored about langchain and it's features , has data about action items  , has data about key decisions made and questions related to topic."""

    prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful AI assistant.
            Use the following context to answer the user's question.
            If the answer is not present in the context, answer normally.

            Context:
            {context}
            """
    ),
        ("human", "{question}")
    ])


    chain=(
        {
            "context":retrieve_db_data,
            "question":RunnablePassthrough()
        } | prompt | get_llm() | StrOutputParser()
    )

    while True:

        user_query=input("You :")

        if(user_query.lower()=="exit"):
            break

        response=chain.invoke(user_query)

        print("Bot : " , response)

# execute_Rag()



        

