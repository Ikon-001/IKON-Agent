import io
import time
from contextlib import redirect_stdout

import agent

NOT_FOUND = ["could not find", "couldn't find", "cannot find", "can't find",
             "no information", "not mention", "does not contain", "doesn't contain"]

CASES = [
    {"q": "When does the library open?", "expect": ["8"], "tool": "read_file"},
    {"q": "When does hostel registration close?", "expect": ["last friday"], "tool": "read_file"},
    {"q": "How many documents do you have?", "expect": ["2", "two"], "tool": "list_files"},
    {"q": "What is 1234 * 5678?", "expect": ["7006652"], "tool": "calculate"},
    {"q": "What is the school fee for 300 level?", "expect": NOT_FOUND, "tool": "read_file"},
    {"q": "At what time does the library shut?", "expect": ["8"], "tool": "read_file"},
    {"q": "What is 15% of 8400?", "expect": ["1260"], "tool": "calculate"},
    {"q": "What is the library's phone number?", "expect": NOT_FOUND, "tool": "read_file"},
    {"q": "What is 48372 * 9183?", "expect": ["444200076"], "tool": "calculate"},
]

RUNS = 3
total = 0

for c in CASES:
    wins = 0
    for _ in range(RUNS):
        agent.TRACE.clear()
        with redirect_stdout(io.StringIO()):
            answer = agent.run_agent(c["q"])
        answer = answer.lower().replace(",", "")
        ok_text = any(e in answer for e in c["expect"])
        ok_tool = c["tool"] is None or c["tool"] in agent.TRACE
        wins += ok_text and ok_tool
        time.sleep(1)
    total += wins
    print(f"{wins}/{RUNS} | {c['q']}")

print(f"\nScore: {total}/{len(CASES) * RUNS}")