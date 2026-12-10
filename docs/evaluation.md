# Evaluation

## Results
Summary table per experiment is in each experiment's README. Here: what held up across them.
Both experiments worked after I fixed some mistakes. Python allowed correct status changes, rejected wrong actions and saved order history.

## Requirements: tested, passed, failed, or not tested
| Requirement | Experiment | Result |
|---|---|---|
| Correct status changes | 1 | 	Passed |
| Wrong actions rejected | 1 | 	Passed |
| Cancel and refund | 1 | 	Passed |
| Save order history | 2 | 	Passed |
| Failed actions not saved | 2 | 	Passed |

## Which part of the scenario put the most pressure on the language?
How did each of my three candidates handle it? Mark what I tested and what I only read in the docs.
Python: I tested it with my two experiments. It worked after I fixed some mistakes.C#: I only researched it. Its static types and enums can help check order statuses. JavaScript: I only researched it. 
It can use objects and conditions to manage order statuses. I did not run the experiments in C# or JavaScript.

## What I learned
- About the language: I learned how to use functions, conditions, lists and dictionaries. I also learned how Python checks different conditions before changing an order status.
- What changed in my learning map: I understood better how Python uses dictionaries to store orders and lists to save history. I also compared Python with Java, which I learned in class.
- Assumptions that turned out wrong: I thought the program would always check orders correctly. But I had problems with some conditions. Sometimes the program could allow a wrong action or save incorrect information in history. I also had an indentation problem in my code. I had to check my code and fix these problems.

## Recommendation
Does the evidence support or reject my original choice? Every claim should trace to a result or a source.
I still recommend Python. My experiments showed that it can handle the main order rules. 

## Tested vs. not tested
- What the experiments showed: Python can check status changes and save order history.
- What they did not show: I did not test a large number of orders or every possible situation. I also did not run the same experiments in C# and JavaScript.

## If I used AI
(Only if I used AI. Otherwise write "I did not use AI.")
How much of what I noticed comes from the language, and how much from how well my tool handled it?
Some of the results came from Python as a programming language, and some came from how I used it in my code. Python made it easier to write conditions, manage order statuses, and store order history. 
However, the results also depended on how well I designed and tested the program. The experiments showed me that both the programming language and the way the tool is used are important.
