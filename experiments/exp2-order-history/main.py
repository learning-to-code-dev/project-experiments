orders = {
    1001: "Placed",
    1002: "Placed",
    1003: "Placed"
}

history = {
    1001: [],
    1002: [],
    1003: []
}

def change_status(order, action):

    if order not in orders:
        print("Unknown order")
        return

    old_status = orders[order]

    if action == "pay" and old_status == "Placed":
        new_status = "Paid"

    elif action == "ship" and old_status == "Paid":
        new_status = "Shipped"

    elif action == "deliver" and old_status == "Shipped":
        new_status = "Delivered"

    elif action == "cancel" and old_status == "Placed":
        new_status = "Cancelled"

    elif action == "cancel" and old_status == "Paid":
        new_status = "Refunded"

    elif action == "refund" and old_status == "Delivered":
        new_status = "Refunded"

    elif action == "return" and old_status == "Delivered":
        new_status = "Returned"

    else:
        print("Action not allowed")
        return

    orders[order] = new_status

    history[order].append(
        action + ": " + old_status + " -> " + new_status
    )

    print(action, "not allowed for", old_status)


# Order 1001
change_status(1001, "pay")
change_status(1001, "ship")
change_status(1001, "cancel")
change_status(1001, "deliver")
change_status(1001, "refund")

# Order 1002
change_status(1002, "cancel")
change_status(1002, "pay")

# Order 1003
change_status(1003, "pay")
change_status(1003, "ship")
change_status(1003, "deliver")
change_status(1003, "return")

print("\nOrder history:")

for order in history:
    print(order, history[order])

print("\nFinal orders:")
print(orders)
