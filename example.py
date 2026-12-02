import os
import sys

from openai import OpenAI

client = OpenAI(
    base_url="https://klyuchora.ru/v1",
    api_key=os.environ["KLYUCHORA_API_KEY"],
)

prompt = sys.argv[1] if len(sys.argv) > 1 else "Привет"
response = client.chat.completions.create(
    model=os.environ["KLYUCHORA_MODEL"],
    messages=[{"role": "user", "content": prompt}],
    max_tokens=200,
)
print(response.choices[0].message.content)
