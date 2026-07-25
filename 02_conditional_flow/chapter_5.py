#Ternary operator
order_amount = float(input("Enter order amount: "))

delivery_fee = 0 if order_amount > 300 else 30
print(f"Your total order amount is {order_amount} hence your delivery fee is {delivery_fee}")