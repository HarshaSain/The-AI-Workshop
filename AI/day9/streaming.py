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

prompt = "Explain how internet works."
message={
    "role" : "user",
    "content" : prompt
}
messages=[message]
# response1=client.chat.completions.create(model=model, messages=messages)
# # print(response1)
# answer=response1.choices[0].message.content
# print(answer)


stream=client.chat.completions.create(model=model, messages=messages,stream=True)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
       print(content, end="", flush=True)