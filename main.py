
import os
from dotenv import load_dotenv
from openai import OpenAI
from cost_calculator import calculate_cost

# 1. Load API Key
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API Key not found!")

# 2. Initialize Client
client = OpenAI(api_key=api_key)

# 3. Model Configuration
MODEL = "gpt-6-luna"

# Prices per 1 million tokens (USD)
# Set these when the provider supplies official pricing.
INPUT_PRICE = None
OUTPUT_PRICE = None

# 4. Prompt Template
prompt_template = """
Explain {topic} in simple words.
Give one practical example.
"""

# 5. Get User Input
topic = input("What would you like to learn about? ")

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI tutor. Explain concepts clearly and simply."
    },
    {
        "role": "user",
        "content": prompt_template.format(topic=topic)
    }
]

# 6. Send Streaming API Request
stream = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    stream=True,
    stream_options={"include_usage": True}
)

# 7. Extract and Display Response
print("\n========== AI Response ==========")

usage = None

for chunk in stream:

    if chunk.choices:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)

    if chunk.usage is not None:
        usage = chunk.usage

print()

# 8. Extract Token Usage
if usage is None:
    raise RuntimeError("Token usage information is unavailable!")

input_tokens = usage.prompt_tokens
output_tokens = usage.completion_tokens
total_tokens = usage.total_tokens

print("\n========== Token Report ==========")
print(f"Input Tokens:  {input_tokens}")
print(f"Output Tokens: {output_tokens}")
print(f"Total Tokens:  {total_tokens}")

# 9. Calculate Cost
print("\n========== Cost Report ==========")

if INPUT_PRICE is not None and OUTPUT_PRICE is not None:

    total_cost = calculate_cost(
        input_tokens,
        output_tokens,
        INPUT_PRICE,
        OUTPUT_PRICE
    )

    print(f"Estimated Cost: ${total_cost:.8f}")

else:
    print("Cost unavailable: Official model pricing not provided.")
