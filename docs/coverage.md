# Requirements coverage

List every client need and rule from my scenario, and which experiment tests it.
Every row needs at least one experiment. Plan at least two experiments.

| Requirement (client need or rule) | Experiment | Test case(s) |
|---|---|---|
| New order starts as Placed | 1 | Create new order |
| All correct status changes work | 1 | Pay, ship, deliver, cancel, refund |

## Experiments
| # | Question it answers | Folder |
|---|---|---|
| 1 | Can Python check order statuses and stop wrong actions? | experiments/exp1-order-validation/ |
| 2 | Can Python save order history and add a new status? | experiments/exp2-order-history/ |
