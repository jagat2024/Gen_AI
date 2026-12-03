#chat promt

#                                                                                                    model(invoke)
#                                                                                                   /           \
#                                                                                                  /             \
#                                                                                            SINGLE MESSAGE     LIST OF MESSAGES
#                                                                                                /   \                 /   \
#                                                                                               /     \               /     \
#                                                                                STATIC MESSAGE      DYNAMIC     STATIC      DYNAMIC
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage,HumanMessage
chat_template=ChatPromptTemplate([
    ("system","you are a helpful Ai {domain} expert"),
    ("human","explain in simple terms what is {topic}")

])

prompt=chat_template.invoke({'domain':'cricket','topic':"dusra"})
print(prompt)