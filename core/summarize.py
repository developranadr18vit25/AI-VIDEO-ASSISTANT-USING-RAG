from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough , RunnableLambda

from dotenv import load_dotenv
load_dotenv()

import os

def get_llm():

    return ChatMistralAI(model="mistral-small-latest")

def split_transcript(transcript:str)->list:

    splitter=RecursiveCharacterTextSplitter(
        chunk_size=3000,
        chunk_overlap=200
    )

    return splitter.split_text(transcript)

def get_summary(transcript:str)->str:

    llm=get_llm()

    prompt=ChatPromptTemplate.from_messages([
        ("system","Summarize this portion of the transcript consisely"),
        ("human","{transcript}")
    ])

    chain=prompt | llm | StrOutputParser()

    chunks=split_transcript(transcript)

    chunk_summaries=[chain.invoke({"transcript":chunk}) for chunk in chunks]

    combined_summary="\n\n".join(chunk_summaries)

    combined_prompt=ChatPromptTemplate.from_messages([
        ("system","Combine this partial summaries into a professional summary of bullet points"),
        ("human","{text}")
    ])

    combined_chain=RunnablePassthrough() | RunnableLambda(lambda x:{"text":x}) | combined_prompt | llm | StrOutputParser()

    final_external_text=combined_chain.invoke(combined_summary)

    return final_external_text
