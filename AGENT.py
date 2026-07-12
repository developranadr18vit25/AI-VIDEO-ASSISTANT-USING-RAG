from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from RagPipeline import execute_Rag
from langchain_mistralai import ChatMistralAI
from langchain.messages import AIMessage
load_dotenv()

llm=ChatMistralAI(model="mistral-small-latest")

agent=create_agent(
    model=llm,
    tools=[execute_Rag],
    system_prompt="You are an AI agent which uses the required tool if needed "

)

while True:

    user_query=input("You : ")

    if user_query.lower()=="exit":
        break

    response=agent.invoke(
        {
            "messages":[
                {
                    "role":"user",
                    "content":user_query
                }
            ]
        }
    )

    print("Bot :" , response['messages'][-1].content)