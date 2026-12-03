from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7,
)
messages=[SystemMessage(content="you are jarvis like bot that gives answer in a friendly and coorect responsible manner")]
while(True):
    user_input=input("you: ")
    if(user_input=="exit"):
          break
    
    messages.append(HumanMessage(content=user_input))
    result=model.invoke(messages)
    messages.append(AIMessage(content=result.content))
    print(messages)
