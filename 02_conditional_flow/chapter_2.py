#Snack system
available_snacks = ("cookie", "samosa")

user_order = input("What would you like? ").strip().lower()

if user_order in available_snacks:
    print(f"Your order of {user_order} is available.")
else:
    print(f"Sorry, {user_order} is not available.")
    exit(1)