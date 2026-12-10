status = "Placed"
history = []

def change_status(action):
  global status

old_status = status

 if action == "pay" and status == "Placed":
    status = "Paid"

elif action == "ship" and status == "Paid":
     status = "Shipped"

elif action == "deliver" and status == "Shipped":
    status = "Delivered"

elif action == "return" and status == "Delivered":
      status = "Returned"

 else:
    print("Action not allowed")
    return

history.append(action + ": " + old_status + " -> " + status)
print(status)


change_status("pay")
change_status("ship")
change_status("cancel")
change_status("deliver")
change_status("return")

print("History:")
for item in history:
    print(item)
