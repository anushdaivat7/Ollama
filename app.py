import os
from dotenv import load_dotenv
load_dotenv()

from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# LangSmith Tracking
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT")
os.environ["LANGCHAIN_TRACING"] = "true"


# PROMPT TEMPLATE 
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Respond to the question asked."),
    ("user", "question: {question}")
])


# STREAMLIT UI

st.title("LangChain Demo with Gemma Model")
input_text = st.text_input("What Question You Have In Mind?")


# OLLAMA MODEL (Fixed)

llm = Ollama(model="gemma:2b")   

output_parser = StrOutputParser()
chain = prompt | llm | output_parser


if input_text:
    st.write(chain.invoke({"question": input_text}))
