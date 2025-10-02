from fastapi import FastAPI
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langsmith import traceable

import streamlit as st
from config import settings

app = FastAPI()

# Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please response to the user queries."),
        ("user", "Question: {question}")
    ]
)

# streamlit framework
st.title('Langchain demo with ope source model')
input_text = st.text_input("Search topic you want: ")

# calling ollama LLAma2 LLm
llm = OllamaLLM(model="llama2")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

@traceable(name="ollama-query")
def ask(question: str):
    return chain.invoke({"question": question})

if input_text:
    st.write(ask(input_text))