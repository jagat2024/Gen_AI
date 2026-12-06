from langchain.chat_models import  init_chat_model
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field


load_dotenv()

 
model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7,
)
class person(BaseModel):
    name:str=Field(description="nameof the people")
    age:int=Field(gt=18,description="age of the person")
    city:str=Field(description="add the city of the person")
parser=PydanticOutputParser(pydantic_object=person)
template=PromptTemplate(
    template="give me a person name ,place, age of a fictional {place} person \n {format_instruction}",
    input_variables=['place'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)
prompt=template.invoke({'place':"nepal"})
result=model.invoke(prompt)
print(parser.parse(result.content))