# Experiment 1: Order Status Validation

**Question it answers:** Can Python validate order status changes and reject actions that are not allowed?
**Requirements it covers:** Check valid order status transitions. Reject invalid actions. Support multiple orders. (see docs/coverage.md)

## How to run
Say where to start (which folder) and every command. Put build output in `out/`. If this experiment reuses code from another, say which file.
```
python main.py
```

## Results
| Case | Input | Expected | Actual | Match? |
|---|---|---|---|---|
| 1 | Placed | Paid | Paid | Yes |
| 2 | ship | Shipped | Shipped | Yes |
| 3 | deliver | Delivered | Delivered | Yes |
| 4 | refund  | Refunded | Refunded | Yes |
| 5 | ship  | Rejected | Rejected | Yes |

## Unresolved errors and what remains untested
No unresolved errors were identified in these test cases. Testing with a large number of orders, databases, and real online payments was not performed.
