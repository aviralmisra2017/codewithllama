Ollama Code Solutions

An AI-powered coding assistant built using LangChain, Ollama, and CodeLlama (7B).

Features

Generate Code: Generate Python code from natural-language prompts.

Explain Code: Understand existing code with step-by-step explanations.

Debug Code: Identify bugs and generate corrected code.

Optimize Code: Get suggestions to improve code while maintaining functionality.

Tech Stack

Python

LangChain

Ollama (CodeLlama 7B)

Streamlit

Run

pip install streamlit langchain langchain-core langchain-ollama python-dotenv
ollama pull codellama:7b
streamlit run codeLlama.py
