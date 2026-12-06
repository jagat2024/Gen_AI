# 04 — Output Parsers in LangChain

## Introduction

Output Parsers in LangChain are used to convert LLM responses into a specific format that can be easily processed and used in Python applications.

Generally, LLMs return responses as text or AIMessage objects. However, real-world applications often require predictable and structured data.

For example:
- Chatbot applications need plain text.
- Data extraction applications need JSON.
- Resume screening applications need structured information.
- AI applications may need validated Python objects.

LangChain provides different ways to handle these requirements.

## Why Do We Need Output Parsers?

Consider:

```python
result = model.invoke("Explain Machine Learning")

print(result)
```

The model generally returns an `AIMessage` object.

We can access the actual response using:

```python
print(result.content)
```

But what if we want the output as:
- A simple Python string?
- A Python dictionary?
- A Pydantic object?
- Data following a predefined schema?

This is where output parsers and structured-output techniques become useful.

---

# 1. StrOutputParser

## What is StrOutputParser?

`StrOutputParser` is a LangChain output parser that extracts the text content from an LLM response and returns it as a simple Python string.

It converts an AIMessage into a string.

### Why Use StrOutputParser?

When we invoke a model:

```python
result = model.invoke("Explain Artificial Intelligence")

print(result)
```

We get an AIMessage object.

We can manually extract the content:

```python
print(result.content)
```

Alternatively, StrOutputParser performs this conversion automatically.

### Syntax

```python
from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()

result = parser.invoke(ai_message)

print(result)
```

### Example 1: Basic Implementation

```python
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7
)

parser = StrOutputParser()

result = model.invoke("Explain Artificial Intelligence")

final_result = parser.invoke(result)

print(final_result)
print(type(final_result))
```

Output type:

```python
<class 'str'>
```

### Example 2: Using LCEL

We can directly connect the model and parser using the pipe operator `|`.

```python
chain = model | StrOutputParser()

result = chain.invoke("Explain Generative AI")

print(result)
```

### Workflow

```text
User Input
    |
    v
   LLM
    |
    v
  AIMessage
    |
    v
StrOutputParser
    |
    v
 Python String
```

### Real-World Use Cases

- Chatbot applications.
- Streamlit AI applications.
- Text generation.
- Summarization.
- Passing generated text to another prompt.

---

# 2. JsonOutputParser

## What is JsonOutputParser?

`JsonOutputParser` is a LangChain output parser that parses JSON-formatted LLM responses into Python dictionaries or lists.

It helps us extract structured information from unstructured text.

### Why Use JsonOutputParser?

Suppose we ask an LLM:

```text
Extract student information:

Rahul is 21 years old and studies Computer Science.
```

A normal response might be:

```text
Rahul is 21 years old and studies Computer Science.
```

But our application needs:

```json
{
    "name": "Rahul",
    "age": 21,
    "course": "Computer Science"
}
```

We can use JsonOutputParser to parse JSON-formatted output.

### Syntax

```python
from langchain_core.output_parsers import JsonOutputParser

parser = JsonOutputParser()

result = parser.invoke(llm_response)

print(result)
```

The result is a Python dictionary for a JSON object or a list for a JSON array.

### Important Method: get_format_instructions()

```python
parser.get_format_instructions()
```

This method generates instructions that guide the LLM to return JSON-formatted output.

We can pass these instructions into a PromptTemplate.

### Example: Implementation

```python
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0
)

parser = JsonOutputParser()

template = PromptTemplate(
    template="""
    Extract the student's information from the following text.

    Return the result in JSON format.

    Text: {text}

    {format_instructions}
    """,
    input_variables=["text"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

chain = template | model | parser

result = chain.invoke({
    "text": "Rahul is 21 years old and studies Computer Science."
})

print(result)
print(type(result))
```

Expected output:

```python
{
    'name': 'Rahul',
    'age': 21,
    'course': 'Computer Science'
}
```

Output type:

```python
<class 'dict'>
```

*Note: The exact keys and values depend on the model's response and instructions. JsonOutputParser parses JSON but does not guarantee business-rule validation.*

### Understanding the Workflow

```text
User Input
    |
    v
PromptTemplate
    |
    v
LLM
    |
    v
JSON Response
    |
    v
JsonOutputParser
    |
    v
Python Dictionary / List
```

### Real-World Use Cases

- Resume information extraction.
- Customer feedback analysis.
- Sentiment analysis.
- Product information extraction.
- Document processing.
- AI data extraction applications.

---

# 3. Structured Output Using with_structured_output()

## What is Structured Output?

Structured Output allows us to instruct an LLM to generate responses following a predefined schema.

Instead of generating random text, the model is guided to return data in a specific structure.

LangChain provides:

```python
model.with_structured_output(schema)
```

It creates a model wrapper that returns structured data according to the supplied schema.

### Why Use Structured Output?

Suppose we want to extract information from a product review.

We need:

```python
{
    "pros": [],
    "cons": [],
    "sentiment": "positive",
    "summary": "..."
}
```

Instead of manually parsing the response, we define a schema and let the model generate structured output.

### Supported Schema Types

We can provide different schema formats:

1. TypedDict
2. Pydantic model
3. JSON Schema

### A. Using TypedDict

```python
from typing_extensions import TypedDict
from typing import Literal

class Review(TypedDict):
    pros: list[str]
    cons: list[str]
    sentiment: Literal["positive", "negative", "mixed"]
    summary: str
```

Connect the schema with the model:

```python
structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    "The phone has an excellent camera but poor battery life."
)

print(result)
```

The output is a dictionary matching the defined structure.

### B. Using Pydantic Schema

```python
from pydantic import BaseModel, Field
from typing import Literal

class Review(BaseModel):

    pros: list[str] = Field(
        description="Positive aspects of the product"
    )

    cons: list[str] = Field(
        description="Negative aspects of the product"
    )

    sentiment: Literal["positive", "negative", "mixed"]

    summary: str = Field(
        description="Overall review summary"
    )
```

Now connect it with the model:

```python
structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    "The phone has a great display and camera, "
    "but its battery backup is poor."
)

print(result)
print(type(result))
```

The output is a Pydantic object.

Access individual fields:

```python
print(result.pros)
print(result.cons)
print(result.sentiment)
print(result.summary)
```

### C. Using JSON Schema

We can also define a schema using JSON Schema.

```python
review = {
    "title": "review",
    "description": "Extract information from a product review",
    "type": "object",
    "properties": {
        "pros": {
            "type": "array",
            "items": {"type": "string"}
        },
        "cons": {
            "type": "array",
            "items": {"type": "string"}
        },
        "sentiment": {
            "type": "string",
            "enum": ["positive", "negative", "mixed"]
        },
        "summary": {
            "type": "string"
        }
    },
    "required": ["pros", "cons", "sentiment", "summary"],
    "additionalProperties": False
}

structured_model = model.with_structured_output(review)

result = structured_model.invoke(
    "The smartphone has a beautiful display, "
    "but heats up during gaming."
)

print(result)
```

### Important: How Does It Work?

```text
User Input
    |
    v
Schema Definition
    |
    v
with_structured_output(schema)
    |
    v
Structured LLM
    |
    v
Structured Response
    |
    v
Python Dictionary / Pydantic Object
```

### Important Parameters

```python
model.with_structured_output(
    schema,
    method="function_calling",
    include_raw=False
)
```

- `schema`: Defines the expected output structure.
- `method`: Controls the structured-output approach supported by the model integration.
- `include_raw`: When True, returns the raw model message, parsed output, and parsing error information.

**Important:** Supported methods depend on the model provider and integration. Groq's LangChain integration supports structured output through function calling and JSON mode in compatible configurations. Always check model support.

### Real-World Use Cases

- Resume screening systems.
- AI-powered document extraction.
- Customer review analysis.
- Automated data processing.
- AI agents that need structured tool inputs.
- Information extraction pipelines.

---

# 4. PydanticOutputParser

## What is PydanticOutputParser?

`PydanticOutputParser` is a LangChain output parser that converts LLM responses into Pydantic model objects.

It uses Pydantic to validate the generated data against a predefined Python schema.

### Why Use PydanticOutputParser?

Suppose an LLM generates student information.

We want:
- Name must be a string.
- Age must be an integer.
- Course must be a string.

Instead of manually checking each field, we define a Pydantic model.

Pydantic validates the data according to the schema.

### What is Pydantic?

Pydantic is a Python library used for data validation and settings management.

It uses Python type annotations to validate data.

### Example: Creating a Pydantic Model

```python
from pydantic import BaseModel, Field

class Student(BaseModel):

    name: str = Field(
        description="Student's full name"
    )

    age: int = Field(
        description="Student's age"
    )

    course: str = Field(
        description="Student's course"
    )
```

### Syntax

```python
from langchain_core.output_parsers import PydanticOutputParser

parser = PydanticOutputParser(
    pydantic_object=Student
)
```

### Important Method: get_format_instructions()

```python
parser.get_format_instructions()
```

It generates formatting instructions based on the Pydantic schema.

These instructions tell the LLM how to generate the expected JSON structure.

### Example: Complete Implementation

```python
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0
)

# 1. Define Pydantic schema

class Student(BaseModel):

    name: str = Field(
        description="Student's full name"
    )

    age: int = Field(
        description="Student's age"
    )

    course: str = Field(
        description="Student's course"
    )

# 2. Create parser

parser = PydanticOutputParser(
    pydantic_object=Student
)

# 3. Create prompt template

template = PromptTemplate(
    template="""
    Extract student information from the following text.

    Text: {text}

    {format_instructions}
    """,
    input_variables=["text"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

# 4. Create LCEL chain

chain = template | model | parser

# 5. Invoke chain

result = chain.invoke({
    "text": "Rahul is 21 years old and studies Computer Science."
})

print(result)

# Access individual fields

print(result.name)
print(result.age)
print(result.course)

print(type(result))
```

Expected output:

```python
Student(
    name='Rahul',
    age=21,
    course='Computer Science'
)
```

Output type:

```python
<class '__main__.Student'>
```

### Understanding Pydantic Validation

Suppose we define:

```python
class Student(BaseModel):
    name: str
    age: int
```

Now:

```python
student = Student(
    name="Rahul",
    age="21"
)
```

Pydantic can convert compatible input values into their expected types.

But invalid values can raise a `ValidationError`.

Example:

```python
student = Student(
    name="Rahul",
    age="twenty"
)
```

This raises a validation error because `"twenty"` cannot be converted into an integer.

### Important Methods

**1. model_dump()**

Converts a Pydantic object into a Python dictionary.

```python
data = result.model_dump()

print(data)
```

**2. model_dump_json()**

Converts the Pydantic object into a JSON string.

```python
json_data = result.model_dump_json()

print(json_data)
```

**3. model_validate()**

Validates Python data against a Pydantic model.

```python
student = Student.model_validate({
    "name": "Rahul",
    "age": 21,
    "course": "Computer Science"
})
```

### Workflow

```text
User Input
    |
    v
Pydantic Schema
    |
    v
PydanticOutputParser
    |
    v
Format Instructions
    |
    v
PromptTemplate
    |
    v
LLM
    |
    v
JSON Response
    |
    v
Pydantic Validation
    |
    v
Pydantic Object
```

### Real-World Use Cases

- Resume parsing.
- Student information extraction.
- API response validation.
- Financial data extraction.
- Document processing.
- AI applications requiring validated data.

---

# 5. Difference Between All Four

| Feature | StrOutputParser | JsonOutputParser | with_structured_output() | PydanticOutputParser |
|---|---|---|---|---|
| Purpose | Extract text | Parse JSON | Generate schema-based output | Parse and validate Pydantic data |
| Schema required | No | No explicit schema required | Yes | Yes |
| Output | String | Dict/List | Dict or Pydantic object | Pydantic object |
| Validation | No | JSON parsing | Depends on schema and method | Pydantic validation |
| Format instructions | No | Yes | Managed by model integration | Yes |
| Main use | Chatbot | JSON extraction | Structured LLM responses | Validated data |

## Important Difference

### JsonOutputParser

```text
LLM → JSON Text → Parser → Python Dictionary
```

### PydanticOutputParser

```text
Pydantic Schema
      |
      v
Format Instructions
      |
      v
LLM → JSON Text → Parser
                       |
                       v
                 Pydantic Object
```

### with_structured_output()

```text
Schema → Structured Model → Structured Response
```

It uses the model integration's structured-output functionality rather than requiring us to manually compose a separate output parser.

---

# 6. Which One Should We Use?

| Requirement | Recommended Approach |
|---|---|
| Simple chatbot response | StrOutputParser |
| Need JSON data | JsonOutputParser |
| Need model-generated schema-based output | with_structured_output() |
| Need Pydantic validation using a parser | PydanticOutputParser |
| Need validated data in production | Structured output with Pydantic schema, plus application-level validation |

**My recommendation:**

For modern AI applications, learn Pydantic and `with_structured_output()` thoroughly. They are especially useful when building AI agents, extraction systems, and backend APIs.

---

# 7. Common Errors

### Error 1: Schema Missing

```python
structured_model = model.with_structured_output()
```

Error:

```text
ValueError: schema must be specified
```

Fix:

```python
structured_model = model.with_structured_output(Student)
```

Always provide a valid schema.

### Error 2: Prompt Variable Mismatch

```python
template = PromptTemplate(
    template="Explain {topic}",
    input_variables=["text"]
)
```

The template expects `topic`, but the declared variable is `text`.

Fix:

```python
template = PromptTemplate(
    template="Explain {topic}",
    input_variables=["topic"]
)
```

### Error 3: Invalid JSON

If the model returns malformed JSON, JsonOutputParser may raise a parsing error.

Fix:
- Use clear JSON formatting instructions.
- Use appropriate schema constraints.
- Handle parsing errors.
- Use structured output when supported.

### Error 4: Pydantic Validation Error

If the parsed data does not satisfy the Pydantic schema, validation can fail.

Fix:
- Check field types.
- Check required fields.
- Provide clear field descriptions.
- Handle ValidationError appropriately.

---


# Quick Revision

```text
OUTPUT PARSERS
     |
     |---- StrOutputParser
     |          |
     |          v
     |        String
     |
     |---- JsonOutputParser
     |          |
     |          v
     |       Dict / List
     |
     |---- PydanticOutputParser
     |          |
     |          v
     |      Pydantic Object
     |
     |---- Structured Output
                |
                v
          Schema-Based Data
```



**End of 04 — Output Parsers** 🚀