[Language] Activity Log [2]: [Order History]

Date: 12/8/2026

NOTES
Use whatever helps: commands, code, errors, screenshots, links, observations, questions, diagrams, "this was weird," or things you want to remember.

Plan (due Thu Dec 3)

Question this experiment answers: Can Python save order history correctly?

What I will implement:  A program that saves successful order changes and keeps the old and new status.

Requirements it covers (see docs/coverage.md): Save successful changes in history, save the action, old status, and new status, do not save failed actions, and add a new status called Returned.

Test cases, with expected results written BEFORE running:

Case type	Input	Expected

Normal: pay to ship, 2 history entries

Boundary / near-miss: pay to ship to deliver, 3 history entries

Invalid / conflicting: ship on Placed, No history entry

Results (due Tue Dec 8)

Code location and how to run: experiments/exp2-order-history/main.py. How to run: python main.py

Actual results next to expected:

Errors, sources, surprises:

DEBRIEF

What actually happened?

What did you learn?

What would you tell another developer so they do not have to rediscover this?

What should you try next? Test order history in Experiment 2.

