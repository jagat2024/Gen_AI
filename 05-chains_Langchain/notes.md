LangChain Chains
1. Chain
Definition: A Chain connects multiple components to perform a specific task.

Example: Input → Prompt → LLM → Output
2. Sequential Chain
Definition: Executes multiple steps one after another, where the output of one step becomes the input of the next step.

Flow: Input → Chain 1 → Chain 2 → Output
chain1 = prompt1 | model | parserchain2 = prompt2 | model | parsersequential_chain = chain1 | chain2result = sequential_chain.invoke({"topic": "AI"})
3. Parallel Chain
Definition: Executes multiple chains simultaneously on the same input and combines their outputs.

Flow: Input → Notes + MCQs → Combined Output
from langchain_core.runnables import RunnableParallelparallel_chain = RunnableParallel({    "notes": prompt1 | model1 | parser,    "quiz": prompt2 | model2 | parser})result = parallel_chain.invoke({"text": text})
4. Conditional Chain
Definition: Selects and executes a particular chain based on a given condition.

Example:
- Python question → Python Chain
- Java question → Java Chain
- Otherwise → General Chain
from langchain_core.runnables import RunnableBranchconditional_chain = RunnableBranch(    (lambda x: "python" in x["question"].lower(), python_chain),    (lambda x: "java" in x["question"].lower(), java_chain),    general_chain)result = conditional_chain.invoke({    "question": "Explain Python"})
5. Important LCEL Components
Component	Meaning
RunnableSequence	Executes steps sequentially
RunnableParallel	Executes multiple tasks simultaneously
RunnableBranch	Executes chains based on conditions
StrOutputParser	Converts output into string
invoke()	Executes a chain
batch()	Executes multiple inputs
stream()	Generates output progressively
6. Difference Between Chains
Chain	Working
Sequential	One after another
Parallel	At the same time
Conditional	Based on conditions
Remember:
- Sequential = Step by step.
- Parallel = Multiple tasks together.
- Conditional = Decision-based execution.
- LCEL = LangChain Expression Language, used to connect components using |.
Note: Modern LangChain uses LCEL and Runnable components to build these workflows.