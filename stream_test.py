from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

stream = client.chat.completions.create(
    model="gpt-6-luna",
    messages=[
        {"role": "user", "content": "Count from 1 to 10 slowly."}
    ],
    stream=True,
    stream_options={"include_usage": True}
)

usage = None

for chunk in stream:

    if chunk.choices:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)

    if chunk.usage is not None:
        usage = chunk.usage

print()

if usage:
    print("Input Tokens:", usage.prompt_tokens)
    print("Output Tokens:", usage.completion_tokens)
    print("Total Tokens:", usage.total_tokens)
else:
    print("Token usage unavailable.")

