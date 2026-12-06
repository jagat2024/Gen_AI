from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()
parser=JsonOutputParser()
model=init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.9
)
template =PromptTemplate(
    template="Tell me about Machine Learning Deep learning \n {format_instruction}",
    input_variables=[],
    partial_variables={"format_instruction":parser.get_format_instructions}
)
# prompt=template.format()
# result=model.invoke(prompt)
# final_result=parser.parse(result.content)
# print(final_result)
chain=template | model | parser
result=chain.invoke({})
print(result)