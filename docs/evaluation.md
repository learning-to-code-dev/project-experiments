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
TODO

## What I learned
- About the language: How to use functions, conditions, lists and dictionaries.
- What changed in my learning map: I understood better how Python uses indentation and how dictionaries store data.
- Assumptions that turned out wrong: I thought checking order statuses would be simple. But I had problems making sure that each action was allowed only for the correct status. I had to change my conditions and test the actions again.

## Recommendation
Does the evidence support or reject my original choice? Every claim should trace to a result or a source.
I still recommend Python. My experiments showed that it can handle the main order rules. 

## Tested vs. not tested
- What the experiments showed: Python can check status changes and save order history.
- What they did not show: I did not test a large number of orders or every possible situation. I also did not run the same experiments in C# and JavaScript.

## If I used AI
(Only if I used AI. Otherwise write "I did not use AI.")
How much of what I noticed comes from the language, and how much from how well my tool handled it?
