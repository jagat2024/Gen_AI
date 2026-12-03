from langchain_core.prompts import PromptTemplate
template=PromptTemplate(
    template= """
    please summarize the research paper titled "{paper_input}" with the following specifications:
    explanation style: {style_input}
    explanation Length:{length_input}
    1. MAthematical Details:
        -Include relevant mathematical formulas equations if present in the paper .
        - explain the mathematical concepts using simple ,intuitive code snippets where applicable.
    2. Analogies:
        -use relatable analogies to simplify complex ideas.
    IF certain information is not present in the paper respond with: "Insufficent information available" instead of guessing.
    ensure summary is clear,accurate and alinger with the provided style and length; 
""",
input_variables=['paper_input','style_input','length_input'],validate_template=True#if we forgetr to give any of the deafult part it will raise the error 
)
template.save("template.json")