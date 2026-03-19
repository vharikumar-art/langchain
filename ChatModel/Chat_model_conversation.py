from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


messages = [
    SystemMessage("You are an expert in social media content strategry"),
    HumanMessage("Give a short tip to create engaging post on intsagram")
]


llm = ChatOpenAI(model = "gpt-4o-mini")

result = llm.invoke(messages)

print(result.content)