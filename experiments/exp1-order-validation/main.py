orders = {
    1001: "Placed",
    1002: "Placed"
}

def change_status(order, action):

    if order not in orders:
        print("Unknown order")
        return

    status = orders[order]

    if action == "pay" and status == "Placed":
        orders[order] = "Paid"

    elif action == "ship" and status == "Paid":
        orders[order] = "Shipped"

    elif action == "deliver" and status == "Shipped":
        orders[order] = "Delivered"

    elif action == "cancel" and status == "Placed":
        orders[order] = "Cancelled"

    elif action == "cancel" and status == "Paid":
        orders[order] = "Refunded"

    elif action == "refund" and status == "Delivered":
        orders[order] = "Refunded"

    elif action not in ["pay", "ship", "deliver", "cancel", "refund"]:
        print("Unknown action")
        return

    else:
        print(action, "not allowed for", status)
        return

    print(order, orders[order])


# Tests
change_status(1001, "pay")
change_status(1001, "ship")
change_status(1001, "deliver")
change_status(1001, "refund")
change_status(1001, "pay")

change_status(1002, "cancel")
change_status(1002, "pay")

change_status(9999, "pay")
change_status(1001, "teleport")

print("\nFinal orders:")
print(orders)
