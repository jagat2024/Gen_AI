'''
why we use prompt template over f strings :
1. there is validate input code which will raise and error in case if you skip a input variable or add an extra input which is not possibele in f strings
2.reusable:we can use promptemplate from lancgain_core.prompts ans genrate the prompt in json frmat that we can use load_prompt and file name where we can just wite :
template=load_prompt("template.json")
prompt=template.invoke(
    {
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    }
)
and it eill make the work easier 
3. Langchain ecosystem: where we can use chains in it where we are continously invoking prompts and model we can do so in one single step which we cannot do in f strings

'''

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate,load_prompt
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

# template=PromptTemplate(
#     template= """
#     please summarize the research paper titled "{paper_input}" with the following specifications:
#     explanation style: {style_input}
#     explanation Length:{length_input}
#     1. MAthematical Details:
#         -Include relevant mathematical formulas equations if present in the paper .
#         - explain the mathematical concepts using simple ,intuitive code snippets where applicable.
#     2. Analogies:
#         -use relatable analogies to simplify complex ideas.
#     IF certain information is not present in the paper respond with: "Insufficent information available" instead of guessing.
#     ensure summary is clear,accurate and alinger with the provided style and length; 
# """,
# input_variables=['paper_input','style_input','length_input'],validate_template=True#if we forgetr to give any of the deafult part it will raise the error 
# )

template=load_prompt("template.json")
# '''prompt=template.invoke(
#     {
#         'paper_input':paper_input,
#         'style_input':style_input,
#         'length_input':length_input
#     }
# )
# '''
if st.button("summarize"):
    chain = template | model
    
#here we are doing chains invoking both template and models in one step

    #result= model.invoke(prompt)
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)