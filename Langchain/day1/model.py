from pathlib import Path
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

# Embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=2
)

result1 = llm.invoke("What is the capital of India?")
#invoke() is a method used to send input to an LLM and get its response.
print(result1.content)
#print(result)
result = embedding_model.encode("Delhi is the capital of India")

print(result.tolist())
