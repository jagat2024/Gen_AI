#static prompt

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7
)

import streamlit as st

st.header("Research Tool")
paper_input=st.selectbox("Select research paper name",["Select...","Attention is All You need","BERT:PRe-Training of DeepBidirectional Transformers","GPT-3:Language Models are FEw-Shot Learners ","Diffusion Models BEat GANs Image Synthesis"])

style_input=st.selectbox("select Explaination style",["Begginer Fridenly","Technical","Code-oriented","Mathematical"])

length_input=st.selectbox("Select Explaination Length", ["short(1-2 paragraph)","Medium(3-4 paragraph)","Long (detailed explaination)"])

#template
template=PromptTemplate(
    template= """
    please summarize the research paper titled "{paper_input}" with the following specifications:
    explanation style: {style_input}
    explanation Length:{length_input}
    1. MAthematical Details:
        -Include relevant mathematical formulas equations if present in the paper .
        - explain the mathematical concepts using simple ,intuitive code snippets where applicable.
    2. Analogies:
        -use relatable analogies to simplify complex ideas.
    IF certain information is not present in the paper respond with: "Insufficent information available" instead of guessing.
    ensure summary is clear,accurate and alinger with the provided style and length; 
""",
input_variables=['paper_input','style_input','length_input']
)
prompt=template.invoke(
    {
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    }
)

if st.button("summarize"):
    result= model.invoke(prompt)
    st.write(result.content)