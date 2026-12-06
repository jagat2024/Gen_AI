from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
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
parser=StrOutputParser()
chain=template1 | model | parser | template2 | model | parser
result=chain.invoke({"topic":"Blacckhole"})
print(result)