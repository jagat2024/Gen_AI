from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7,
)
prompt1=PromptTemplate(
    template="generate a detailed report on the  {topic}",
    input_variables=["topic"]
)
prompt2=PromptTemplate(
    template="generate a 5 pointer summary from the following text \n {text}",
    input_variables=["text"]
)

parser=StrOutputParser()

chain=prompt1 | model | parser | prompt2 | model |parser
print(chain.invoke({"topic":"EMployement in india"}))