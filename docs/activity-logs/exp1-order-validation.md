# [Language] Activity Log [1]: [Order Status]

**Date:** 12/3/2026

## NOTES
Use whatever helps: commands, code, errors, screenshots, links, observations, questions, diagrams, "this was weird," or things you want to remember.

I had problems with some conditions. The program did not always check the order status correctly. I had to change the conditions and test the actions again. After fixing the code, the program worked better.
Tried different actions with the same order. Sometimes I was confused about which actions should be allowed after an order changed its status. I learned that every action needs its own condition. I tested different combinations to make sure the program worked correctly.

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
- Errors, sources, surprises: At first, was problem with the order status. The program did not always change the status correctly. I checked my if/else conditions and found a mistake. I fixed it and tried again. After that, the program worked better and rejected wrong actions.

## DEBRIEF
1. What actually happened?  the program did not always check the order status correctly. Some conditions needed to be changed. I tested different actions, fixed the code and ran it again. In the end, the program correctly changed statuses and rejected wrong actions.
2. What did you learn? I learned that the order status must be checked before changing it. I also learned that a small mistake in an if statement can cause problems.
3. What would you tell another developer so they do not have to rediscover this? Check the current status before changing it.
4. What should you try next? Test how Python saves order history.
