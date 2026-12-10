# [Language] Activity Log [1]: [Order Status]

**Date:** 12/3/2026

## NOTES
Use whatever helps: commands, code, errors, screenshots, links, observations, questions, diagrams, "this was weird," or things you want to remember.

### Plan (due Thu Dec 3)
- Question this experiment answers: Can Python check order statuses and stop wrong actions?
- What I will implement: A small program that creates orders and checks if an action is allowed for the current status.
- Requirements it covers (see docs/coverage.md): New orders start as Placed, Correct status changes, and Wrong actions are rejected.
- Test cases, with expected results written BEFORE running:

| Case type | Input | Expected |
|---|---|---|
| Normal | pay to ship | Order becomes Shipped |
| Boundary / near-miss | cancel on Placed | Order becomes Cancelled |
| Invalid / conflicting | ship on Placed | Action rejected |

### Results (due Tue Dec 8)
- Code location and how to run: experiments/exp1-order-validation/main.py and run: python main.py
- Actual results next to expected: The expected output is listed in the README. Actual results must be confirmed by running the program.
- Errors, sources, surprises: To be completed after running.

## DEBRIEF
1. What actually happened? To be completed after running.
2. What did you learn? I learned how to use if/else to check order statuses.
3. What would you tell another developer so they do not have to rediscover this? Check the current status before changing it.
4. What should you try next? Test how Python saves order history.
