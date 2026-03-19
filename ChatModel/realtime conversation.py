from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

chat_history = []  # use as chat history

system_messege=SystemMessage(content="You are a helpful AI assistant.")
chat_history.append(system_messege)

#chat loop
while True:
    query = input("User: ")
    if query.lower() == "exit":
        print("Exiting chat...")
        break
    chat_history.append(HumanMessage(content=query)) #add user message

    # GetAI Response
    result  = model.invoke(chat_history)
    response = result.content
    chat_history.append(AIMessage(content=response)) # add AI response

    print("AI:", response)

print("Chat Ended.")
print("Final Chat History:")
print(chat_history)