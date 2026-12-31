from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM
load_dotenv()

st.title("Ollama Code Solutions ")
query_user= st.text_input("Enter your code or prompt")
st.sidebar.title("Settings")


model=OllamaLLM(model="codellama:7b")
task=st.sidebar.selectbox('Select the task : ',['Generate Code','Explain Code','Debug Code','Optimize code'])

def generate_response(query,task):
    if(task == 'Generate Code'):
        prompt = ChatPromptTemplate.from_messages([
            ("system",
             "You are an expert Python code generator.Only generate the code and do not return anything else. just pure python code"),
            ("human", "Generate Python code for: {input}")
        ])

        chain = prompt | model
        s = chain.invoke({"input": query})
        return s

    if(task == 'Explain Code'):
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert Python tutor. Explain code simply, step by step."),
            ("human", "Explain this Python code:\n{code}")
        ])

        chain = prompt | model
        return chain.invoke({"code": query})

    if(task == 'Debug Code'):
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert Python debugger. Identify bugs, explain them and provide corrected code."),
            ("human", "Find and fix bugs in this code:\n{code}")
        ])

        chain = prompt | model
        return chain.invoke({"code": query})

    if(task == 'Optimize code'):
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert Python code optimizer. Give 2-3 points to optimize the code keeping functionality same."),
            ("human", "Give suggestions to optimize the code:\n{code}")
        ])

        chain = prompt | model
        return chain.invoke({"code": query})


if st.button("Answer"):
    if query_user :
        response= generate_response(query_user, task)
        st.write(response)
    else:
        st.warning("Please enter some query")