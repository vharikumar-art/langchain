from dotenv import load_dotenv
from google.cloud import firestore
from langchain_google_firestore import FirestoreChatMessageHistory 
from langchain_openai import ChatOpenAI

load_dotenv()


PROJECT_ID = "langchain-8490e" 
SESSION_ID = "user_1234"
COLLECTION_NAME = "chat_history"

# Initialize Firestore client
print("Initializing Firestore client...")
client = firestore.Client(project=PROJECT_ID)

# Initialize Firestore chat message history
print("Setting up Firestore chat message history...")
chat_history = FirestoreChatMessageHistory(
    session_id=SESSION_ID,
    collection=COLLECTION_NAME,
    client=client,
)
print("Initialized chat history")
print("Current Chat History:",chat_history.messages)

# Initialize Chat Model
model = ChatOpenAI()

print("Start chatting with the AI. Type 'exit' to quit.")

while True:
    human_input = input("User: ")
    if human_input.lower() == "exit":
        break

    chat_history.add_user_message(human_input)

    ai_response = model.invoke(chat_history.messages)
    chat_history.add_ai_message(ai_response.content)

    print(f"AI: {ai_response.content}")