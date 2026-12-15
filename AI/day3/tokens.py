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
prompt1 = "Hi!"
prompt2 = "Explain time travel in Detail but under 100 words"
prompt3 = "Write a 1000 word essay on Machine learning"

prompts=[prompt1,prompt2,prompt3]
for prompt in prompts:
    message={
        "role": role,
        "content": prompt
    }

    message = [message]
    response = client.chat.completions.create(
        model=model, 
        messages=message,
        max_tokens=500)
    usage=response.usage
    print(f"Prompt: {prompt} --> tokens: {usage.prompt_tokens} completion_tokens: {usage.completion_tokens} total tokens: {usage.total_tokens}  Finish Reason: {response.choices[0].finish_reason}")
