from groq import Groq

client = Groq()
resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "In one sentence, what is an AI agent?"}],
)
print(resp.choices[0].message.content)