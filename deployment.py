import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
import streamlit as st

load_dotenv()


st.sidebar.title("Ollama Configuration")

ollama_base_url = st.sidebar.text_input(
    "Ollama Base URL",
    value=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
)

ollama_model = st.sidebar.text_input(
    "Ollama Model",
    value=os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")
)
ollama_api_key = st.sidebar.text_input(
    "API Key (not required for Ollama)",
    type="password"
)
if not ollama_model:
    st.info("enter the your ollama model name")
    st.stop()

llm = ChatOllama(
    model="qwen2.5:1.5b"
)


st.title("Ask Anything")

question = st.text_input("Enter the question")

if question:
    response = llm.invoke(question)
    st.write(response.content)
