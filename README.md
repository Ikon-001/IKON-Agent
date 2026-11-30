# IKON Agent

I am building an AI agent from scratch, one layer at a time, to understand how agents work from the inside. I write every layer by hand without an agent framework, and I score each layer with an eval before I tag it.

## Layers

| Layer | What it adds                                                                       | Eval score | Tag       |
| ----- | ---------------------------------------------------------------------------------- | ---------- | --------- |
| 1     | A hand-written tool-calling loop on Groq, with a calculator and two document tools | 27/27      | `layer-1` |

## What I learned in Layer 1

The model decides for itself whether to use a tool, so a tool being available does not mean it gets used. My first eval showed the agent doing arithmetic in its head, and one change to the system message fixed that. A question with no answer in my documents passed only one time in three until I told the agent to read every document before giving up, after which it passed every time. The eval is small, with nine questions run three times each, so I treat the score as a record of progress and not as proof of reliability.

## Run it

These commands are for Git Bash on Windows.

```
py -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
export GROQ_API_KEY="your-key-here"
py agent.py
py eval.py
```

My API key lives only in my terminal session and never in a file in this repository.
