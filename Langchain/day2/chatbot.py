from langchain_groq import ChatGroq
from pathlib import Path
from dotenv import load_dotenv

root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

model = ChatGroq(model="openai/gpt-oss-120b")

chat_history = []

while True:
    user_input = input('You: ')
    chat_history.append(user_input)
    if user_input == "exit":
        print("Goodbye")
        break
    result = model.invoke(chat_history)
    print("AI: ", result.content)
print(chat_history)
