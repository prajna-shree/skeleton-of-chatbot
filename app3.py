import os
from dotenv import load_dotenv
from groq import Groq
import streamlit as st

load_dotenv()

client= Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title(" DCL AI Chatbot")
st.sidebar.title("Recent Chat History")

#this logic is to store the chat history in the session state so that it can be accessed later
if "chat" not in st.session_state:
    st.session_state.chat=[]
    
#we use this loop to display the chat history in the chat window
for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        
        
 #this accept the input from user   
user_prompt = st.chat_input("Please type your prompt")

if user_prompt:
    #this are appending the prompt to the chat
    st.session_state.chat.append({"role":"user","content":user_prompt})
    with st.chat_message("user"):
        st.write(user_prompt)
        
    messages = [{"role":"system","content":"You are a helpful assistant."}]+st.session_state.chat
    
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.5,
    )
    reply=response.choices[0].message.content
    
    st.session_state.chat.append({"role":"assistant","content":reply})
    with st.chat_message("assistant"):
        st.write(reply)