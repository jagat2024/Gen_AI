#static prompt

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7
)

import streamlit as st

st.header("Research Tool")
user_input= st.text_input("enter your prompt:")
if st.button("summarize"):
    result= model.invoke(user_input)
    st.write(result.content)