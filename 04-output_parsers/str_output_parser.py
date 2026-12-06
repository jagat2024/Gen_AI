from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
load_dotenv()
model=init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7,
)
#1st prompt -> detailed prompt
template1=PromptTemplate(
    template="Write a detailed report on the {topic} ",
    input_variables=["topic"]
)

#2nd prompt-> summary
template2= PromptTemplate(
    template="write a 15 line summary on the following text {text}",
    input_variables=['text']
)

prompt1= template1.invoke({'topic':"BlackHole"})

result=model.invoke(prompt1)

prompt2=template2.invoke({"text":result.content})

result1=model.invoke(prompt2)

print(result1.content)