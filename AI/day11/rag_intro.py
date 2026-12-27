import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

My_api_key = os.getenv("GROQ_API_KEY")
if not My_api_key:
    raise ValueError("Apikey error")

client = Groq(api_key = My_api_key)

model = "openai/gpt-oss-120b"

# step 1
knowledge_base={
    "age" : " The age of Harsha is 24 years",
    "net worth" : "The net worth of Harsha is 320000"
}

# step 2 retreieval
def retrieve_info(question):
    question=question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net worth"]
    else:
        return None
def ask_llm(question):
    context=retrieve_info(question)

    sys_prompt=f"""answer in one line only. Answer only based on this context. do not hallucinate. Context: {context}"""
    system_message={
        "role": "system",
        "content": sys_prompt

    }
    message={
        "role": "user",
        "content": question
    }
    messages=[system_message, message]
    response=client.chat.completions.create(model=model, messages=messages)
    answer=response.choices[0].message.content
    return answer


question="what is Justin Bieber's net worth?"
print(ask_llm(question))