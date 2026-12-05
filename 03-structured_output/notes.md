# 03 — Structured Output in LangChain

## 1. What is Structured Output?

Structured Output means generating an AI response in a predefined format instead of receiving plain text.

Normally, an LLM returns unstructured text:

```text
The movie is Inception. It was released in 2010.
It is a science fiction movie directed by Christopher Nolan.
```

But sometimes we need data in a specific format, such as JSON, a Python dictionary, or a Pydantic object.

Example:

```json
{
    "title": "Inception",
    "release_year": 2010,
    "genre": "Science Fiction",
    "director": "Christopher Nolan"
}
```

**Definition:** Structured Output allows us to constrain or guide LLM responses into a predefined schema so that the output can be easily consumed by applications.

## 2. Why Do We Need Structured Output?

LLMs are primarily designed to generate natural language. However, real-world applications often need predictable data.

For example:

- Movie information extraction
- Resume parsing
- Customer information extraction
- Sentiment analysis
- Product recommendations
- API response generation
- AI agents that need to call tools

### Without Structured Output

```python
response = model.invoke("Tell me about Inception")
print(response.content)
```

The response is plain text and its format may change.

### With Structured Output

```python
{
    "title": "Inception",
    "release_year": 2010,
    "genre": "Sci-Fi"
}
```

Now we can directly access individual fields.

```python
print(response.title)
print(response.release_year)
```

## 3. Different Ways to Generate Structured Output

LangChain supports multiple approaches:

1. TypedDict
2. Pydantic
3. JSON Schema
4. Model's Native Structured Output

---

## 4. Structured Output Using TypedDict

`TypedDict` allows us to define the expected structure of a dictionary.

### Example

```python
from typing_extensions import TypedDict
from langchain.chat_models import init_chat_model

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0
)

class Movie(TypedDict):
    title: str
    release_year: int
    genre: str
    director: str

structured_model = model.with_structured_output(Movie)

response = structured_model.invoke(
    "Tell me about Inception movie"
)

print(response)
```

### Expected Output

```python
{
    'title': 'Inception',
    'release_year': 2010,
    'genre': 'Science Fiction',
    'director': 'Christopher Nolan'
}
```

### Important Points

- `TypedDict` defines the expected dictionary structure.
- `with_structured_output()` configures the model to return structured data.
- Fields have associated type annotations.
- The returned result is generally a dictionary.
- Type annotations alone do not provide runtime validation like Pydantic.

---

## 5. Structured Output Using Pydantic

Pydantic is a Python library used for data validation and parsing.

It allows us to define a schema using Python classes.

### Example

```python
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0
)

class Movie(BaseModel):

    title: str = Field(description="Name of the movie")

    release_year: int = Field(
        description="Release year of the movie"
    )

    genre: str = Field(
        description="Genre of the movie"
    )

    director: str = Field(
        description="Director of the movie"
    )

structured_model = model.with_structured_output(Movie)

response = structured_model.invoke(
    "Tell me about Inception movie"
)

print(response)
print(response.title)
print(response.release_year)
print(response.model_dump())
```

### Expected Output

```python
title='Inception'
release_year=2010
genre='Science Fiction'
director='Christopher Nolan'
```

### Understanding Pydantic

**BaseModel**

All Pydantic models inherit from `BaseModel`.

**Field()**

Used to provide additional information about a field, including descriptions, constraints, and metadata.

**model_dump()**

Converts a Pydantic model into a Python dictionary.

```python
movie_data = response.model_dump()

print(movie_data["title"])
```

### Adding Validation

We can also define constraints.

```python
from pydantic import BaseModel, Field

class Movie(BaseModel):

    title: str

    release_year: int = Field(
        ge=1888,
        le=2100,
        description="Valid movie release year"
    )

    rating: float = Field(
        ge=0,
        le=10
    )
```

Here:

- `ge` means greater than or equal to.
- `le` means less than or equal to.

Pydantic validates the resulting data against these constraints.

---

## 6. Structured Output Using JSON Schema

We can also define the expected output using JSON Schema.

Example:

```python
schema = {
    "title": "Movie",
    "description": "Information about a movie",
    "type": "object",
    "properties": {
        "title": {
            "type": "string"
        },
        "release_year": {
            "type": "integer"
        },
        "genre": {
            "type": "string"
        }
    },
    "required": [
        "title",
        "release_year",
        "genre"
    ],
    "additionalProperties": False
}

structured_model = model.with_structured_output(schema)

response = structured_model.invoke(
    "Tell me about Inception"
)

print(response)
```

JSON Schema is useful when we want to define a schema independently of Python classes.

---

## 7. Include Raw Model Output

Sometimes we need both:

1. Parsed structured data
2. Original AI message

We can use `include_raw=True`.

```python
structured_model = model.with_structured_output(
    Movie,
    include_raw=True
)

response = structured_model.invoke(
    "Tell me about Inception"
)

print(response["raw"])
print(response["parsed"])
print(response["parsing_error"])
```

The returned dictionary contains:

| Key | Meaning |
|---|---|
| raw | Original AI message |
| parsed | Parsed structured response |
| parsing_error | Parsing error, if any |

This is useful for debugging and inspecting model responses.

---

## 8. How Does Structured Output Work Internally?

The general workflow:

1. We define a schema.
2. LangChain passes the schema to the model using a supported structured-output mechanism.
3. The model generates a response according to that schema.
4. LangChain parses the response.
5. The application receives structured data.

### Workflow

```text
User Input
    |
    v
LLM
    |
    v
Structured Output Schema
    |
    v
Model Response
    |
    v
Parsing / Validation
    |
    v
Python Object / Dictionary
    |
    v
Application
```

**Important:** The exact implementation depends on the model provider and its capabilities. Some models support native structured output, while others use tool/function-calling or other strategies.

---

## 9. Real-World Use Cases

| Application | Structured Fields |
|---|---|
| Resume Parser | Name, Skills, Experience |
| Movie Extractor | Title, Year, Genre |
| Sentiment Analysis | Sentiment, Confidence |
| Invoice Extractor | Invoice ID, Amount, Date |
| Chatbot | Intent, Entities |
| Recommendation System | Product, Price, Category |

### Example: Resume Parser

```python
class Resume(BaseModel):

    name: str

    skills: list[str]

    experience_years: int

    education: str

structured_model = model.with_structured_output(Resume)

response = structured_model.invoke(
    "Extract information from this resume: ..."
)

print(response.model_dump())
```

---

## 10. TypedDict vs Pydantic

| Feature | TypedDict | Pydantic |
|---|---|---|
| Defines schema | Yes | Yes |
| Type hints | Yes | Yes |
| Runtime validation | No | Yes |
| Field descriptions | Not directly | Yes |
| Constraints | No built-in validation | Yes |
| Output | Dictionary | Pydantic object |
| Best for | Lightweight schemas | Validated application data |

**Recommendation:** Use Pydantic when you need validation, constraints, and reliable data handling.

---

## 11. Common Mistakes

1. Forgetting to inherit from `BaseModel` when using Pydantic.
2. Using incorrect field types.
3. Expecting `TypedDict` to perform runtime validation.
4. Assuming every LLM supports every structured-output method.
5. Not handling parsing errors.
6. Assuming structured output guarantees factual correctness.

**Important:** Structured output guarantees neither factual accuracy nor that the extracted information exists in the source. Always validate important data.

---

## 12. Interview Questions

**Q1. What is Structured Output in LangChain?**

It is a technique to get LLM responses in a predefined schema such as JSON, TypedDict, or Pydantic models.

**Q2. Why do we use Pydantic?**

For data validation, type checking, constraints, and converting model responses into structured Python objects.

**Q3. What is `with_structured_output()`?**

A LangChain method that configures a chat model to return output according to a specified schema.

**Q4. Difference between TypedDict and Pydantic?**

TypedDict provides type hints for dictionaries, whereas Pydantic provides runtime data validation and additional features.

**Q5. What is `include_raw=True`?**

It returns the original model message along with parsed output and any parsing error.

**Q6. Does Structured Output guarantee correct information?**

No. It controls the response format, not the factual correctness of the generated information.

---

## 13. Practical Task

Build a **Movie Information Extractor**.

Requirements:

- Take a movie name from the user.
- Extract title.
- Extract release year.
- Extract genre.
- Extract director.
- Extract cast.
- Extract IMDb rating (only if available).
- Return the result as a Pydantic object.
- Convert the result into a dictionary using `model_dump()`.

**Goal:** Understand how LLMs transform unstructured natural language into structured application-ready data.

---

## 14. Key Takeaways

- Structured Output converts LLM responses into predictable data formats.
- `TypedDict` defines dictionary structure.
- `Pydantic` provides runtime validation.
- `JSON Schema` defines a language-independent schema.
- `with_structured_output()` is the main LangChain interface.
- `include_raw=True` helps with debugging.
- Structured data makes LLM integration easier in real-world applications.

**Next Topic:** Output Parsers in LangChain — StrOutputParser, JsonOutputParser, PydanticOutputParser.