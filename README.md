**Ollama Embeddings + LLM Chatbot (Using LangChain + Streamlit)**

This project demonstrates how to use Ollama, LangChain, and local LLM models (model="gemma:2b") to build a chatbot with embeddings, prompt templates, and Streamlit UI.

**🚀 Features**

Local LLM inference using Ollama

Embedding-based question answering

ChatPromptTemplate with system + user instructions

Simple Streamlit frontend

No API costs — fully offline

**🧠 Models Supported**

gemma:2b



any GGUF model supported by Ollama

**📦 Installation**
conda create -n ollama python=3.10 -y
conda activate ollama
pip install -r requirements.txt

**▶️ Run App**
streamlit run app.py

**🛠️ Run Model in Terminal**
ollama pull gemma:2b


**🧩 Tech Stack**

Python

Streamlit

LangChain

Ollama

Local LLMs 
