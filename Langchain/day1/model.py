from pathlib import Path
from langchain_groq import ChatGroq
from dotenv import load_dotenv

root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

result = llm.invoke("What is the capital of India?")

print(result.content)
