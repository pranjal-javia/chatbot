import requests
import streamlit as st

def get_local_llm_response(input_text):
  response = requests.post("http://localhost:8000/essay/invoke", 
                           json = {
                             'input': {
                               'topic': input_text
                             }
                           })
  
  return response.json()['output']

st.title("Langchain Demo With LLAMA2 API")
input_text = st.text_input("Write an eassy on ")

st.write(get_local_llm_response(input_text))
