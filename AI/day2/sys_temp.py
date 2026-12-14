import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

My_api_key = os.getenv("GROQ_API_KEY")
if not My_api_key:
    raise ValueError("Apikey error")

client = Groq(api_key = My_api_key)
models = client.models.list()

for m in models.data:
    print(m.id)

model = "openai/gpt-oss-120b"
role = "user"
prompt = "I Hate you too"
message_system={
    "role" : "system",
    "content": "You are my enemy"
}
message = {
    "role" : "user",
    "content" : prompt
}
message = [message_system, message]
response = client.chat.completions.create(
    model=model, 
    messages=message,
    temperature=2)
# print(response)

answer = response.choices[0].message.content
print(answer)