from RAG.components import retrieve_db_data
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from RAG.components import get_llm
from langchain_core.output_parsers import StrOutputParser



def execute_Rag():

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
        } | prompt | get_llm | StrOutputParser()
    )

    while True:

        user_query=input("You :")

        if(user_query.lower()=="exit"):
            break

        response=chain.invoke(user_query)

        print("Bot : " , response)

execute_Rag()



        

