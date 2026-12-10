[Language] Activity Log [2]: [Order History]

Date: 12/8/2026

NOTES
Use whatever helps: commands, code, errors, screenshots, links, observations, questions, diagrams, "this was weird," or things you want to remember.

 I had an indentation error in my code. I also needed to check that rejected actions were not saved in history. I fixed the code and ran the program again. After that, the history worked correctly.
 I was not sure how to connect the order history with different orders. I also wanted to make sure that each order had its own history. I tested different orders to understand how lists and dictionaries work together.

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

Actual results next to expected: Expected results are listed above. Actual results must be confirmed by running the program.

Errors, sources, surprises: Were problems saving the order history. I was not sure how to add new information to a list. I tried using append() and tested the program again. After fixing the code, successful changes appeared in the history.
Program showed an IndentationError. It was a problem with the spaces in my code. Python needs correct indentation. I fixed the spaces and tried again.

DEBRIEF

What actually happened? Were problems saving order changes in the history. I also had an indentation error. I fixed the code and tested it again. In the end, the program saved successful actions and did not save rejected actions. It also worked with different orders.

What did you learn? How to use a list to save information and how to use append() in Python.

What would you tell another developer so they do not have to rediscover this? Only save successful changes in history.

What should you try next? Test more actions and different order statuses.
