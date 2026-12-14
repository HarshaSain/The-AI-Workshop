import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
# load_dotenv()
root_dir = Path(__file__).resolve().parents[1]
load_dotenv(root_dir / ".env")

My_api_key = os.getenv("GROQ_API_KEY")
if not My_api_key:
    raise ValueError("Apikey error")

client = Groq(api_key = My_api_key)

model = "openai/gpt-oss-120b"

role = "user"
prompt = "Do you know Justin Bieber"
message = {
    "role" : "user",
    "content" : prompt
}
message = [message]
response = client.chat.completions.create(
    model=model, 
    messages=message)
# print(response)

answer = response.choices[0].message.content
print(answer)