from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# print("DEBUG KEY:", os.getenv("OPENAI_API_KEY"))

llm = ChatOpenAI(model = "gpt-4o-mini")

result = llm.invoke("what is the square root of of 49")

print(result.content)