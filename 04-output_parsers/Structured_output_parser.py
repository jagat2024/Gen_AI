from langchain_classic.output_parsers import (
    StructuredOutputParser,
    ResponseSchema
)

from langchain_core.prompts import PromptTemplate
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7,
)

# 1. Define response schema
schema = [
    ResponseSchema(
        name="fact_1",
        description="Give me the first fact"
    ),
    ResponseSchema(
        name="fact_2",
        description="Give me the second fact"
    ),
    ResponseSchema(
        name="fact_3",
        description="Give me the third fact"
    )
]

# 2. Create parser
parser = StructuredOutputParser.from_response_schemas(schema)

# 3. Create prompt template
template = PromptTemplate(
    template="""
    Give me 3 interesting facts about {topic}.

    {format_instructions}
    """,
    input_variables=["topic"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

# 4. Generate prompt
prompt = template.invoke({"topic": "Black Hole"})

# 5. Get LLM response
result = model.invoke(prompt)

# 6. Parse LLM response
final_result = parser.parse(result.content)

print(final_result)
print(type(final_result))