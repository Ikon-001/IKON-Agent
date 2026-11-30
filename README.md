# IKON Agent

I am building an AI agent in Python from scratch, one layer at a time, without an agent framework. Every layer is tested with an eval and tagged in git, so the progress is measurable.

## How it works

The agent runs a loop. The model reads the question and decides whether it needs a tool, my code runs that tool, the result goes back to the model, and the cycle repeats until the model can answer. The agent currently has three tools: a calculator, a tool that lists documents, and a tool that reads a document. A step limit and error handling stop the loop from running away or crashing.

## Evaluation

`eval.py` runs nine questions three times each and checks both the answer and which tool the agent used. The current score is 27/27. The test set is small, so I treat the score as a record of progress and not as proof of reliability, and I will make the test harder as the agent grows.

## Layers

| Layer | What it adds                                                    | Status      | Tag       |
| ----- | --------------------------------------------------------------- | ----------- | --------- |
| 1     | Tool-calling loop on Groq, with a calculator and document tools | Done, 27/27 | `layer-1` |
| 2     | Memory across sessions                                          | Planned     |           |
| 3     | Search over real documents                                      | Planned     |           |
| 4     | Planning and self-checking                                      | Planned     |           |
| 5     | Remote control through Telegram                                 | Planned     |           |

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

The API key lives only in the terminal session and is never stored in this repository.
