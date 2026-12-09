from langchain.chat_models import init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
model1 = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7,
)
model2=ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7
)
prompt1=PromptTemplate(
    template=("Generate a short and simple  notes from the following tesxt\n {text}"),
    input_variables=['text']
)
prompt2=PromptTemplate(
    template="generate 5 short mcq from the following {text}",
    input_variables=["text"]
)

prompt3=PromptTemplate(
    template="Merge the provided notes and quiz into a single document  notes -> {notes} and quiz -> {quiz}"
)
parser=StrOutputParser()
parallel_chain= RunnableParallel({
    'notes': prompt1 | model1 | parser,
    'quiz': prompt2 | model2 |parser
})
merge_chain=prompt3|model1|parser
chain=parallel_chain | merge_chain
text="""
Machine Learning is a subset of Artificial Intelligence that enables
computers to learn from data and make predictions or decisions without
being explicitly programmed.

There are three main types of Machine Learning:

1. Supervised Learning:
The model learns from labelled data. It is mainly used for classification
and regression tasks. Examples include spam detection and house price
prediction.

2. Unsupervised Learning:
The model learns from unlabelled data and identifies hidden patterns.
Examples include customer segmentation and clustering.

3. Reinforcement Learning:
The model learns through trial and error by interacting with an
environment. It receives rewards for good actions and penalties for
bad actions. Examples include robotics and game-playing AI.

A dataset is generally divided into training and testing datasets.
The training dataset is used to train the model, while the testing
dataset evaluates how well the model performs on unseen data.

Overfitting occurs when a model performs well on training data but
poorly on unseen data. Underfitting occurs when a model fails to learn
the patterns in the training data properly.

Common Machine Learning algorithms include Linear Regression,
Logistic Regression, Decision Trees, Random Forest, K-Nearest Neighbors
(KNN), and Support Vector Machines (SVM).
"""   

result=chain.invoke({"text":text})
print(result)