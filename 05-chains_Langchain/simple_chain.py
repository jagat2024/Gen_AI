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
prompt=PromptTemplate(
    template='tell me about the {topic}',
    input_variables=['topic']
)
parser=StrOutputParser()

chain= prompt | model |  parser
result=chain.invoke({"topic":"Machine Learning"})
# print(result) 
chain.get_graph().print_ascii()