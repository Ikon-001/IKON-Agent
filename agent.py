import json
import os
from groq import Groq

client = Groq()
MODEL = "openai/gpt-oss-120b"
DOCS_DIR = "docs"
SYSTEM = (
    "You are a helpful assistant. Use your tools when they help. "
    "Always use the calculate tool for any arithmetic, even simple sums, "
    "and never work out numbers yourself. "
    "File names do not tell you what a document contains. "
    "For any factual question that is not arithmetic, you must read every document "
    "with read_file before answering, and you must never say you could not find "
    "something until you have read all of them. "
    "If no document contains the answer, say you could not find it. "
    "Answer in plain text only, with no LaTeX or markdown."
)


tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate a basic arithmetic expression, e.g. '12 * (3 + 4)'.",
            "parameters": {
                "type": "object",
                "properties": {"expression": {"type": "string"}},
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List the names of the documents available to read.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the text of one document by its file name.",
            "parameters": {
                "type": "object",
                "properties": {"filename": {"type": "string"}},
                "required": ["filename"],
            },
        },
    },
]


def calculate(expression):
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return "Error: only basic arithmetic is allowed"
    return str(eval(expression))


def list_files():
    names = sorted(os.listdir(DOCS_DIR))
    return "\n".join(names) if names else "No documents found."


def read_file(filename):
    path = os.path.join(DOCS_DIR, os.path.basename(filename))
    if not os.path.isfile(path):
        return f"Error: {filename} not found"
    with open(path, encoding="utf-8") as f:
        return f.read()[:4000]


TOOLS = {"calculate": calculate, "list_files": list_files, "read_file": read_file}
TRACE = []


def run_agent(question, max_steps=6):
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": question},
    ]
    for step in range(max_steps):
        resp = client.chat.completions.create(model=MODEL, messages=messages, tools=tools)
        msg = resp.choices[0].message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments or "{}")
            TRACE.append(call.function.name)
            try:
                out = TOOLS[call.function.name](**args)
            except Exception as e:
                out = f"Error: {e}"
            print(f"[step {step + 1}] {call.function.name}({args}) -> {out[:80]}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": str(out)})
    return "Stopped: step limit reached."


if __name__ == "__main__":
    while True:
        q = input("\nYou: ").strip()
        if not q:
            break
        print("Agent:", run_agent(q))