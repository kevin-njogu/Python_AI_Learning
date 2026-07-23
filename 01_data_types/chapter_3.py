#Strings
tea_type = "Ginger Tea"

## Strings are immutable - new reference will be created and the ID will change
customer_name = "Cess"
print(f"The customer name is {customer_name}")
print(f"Customer name id is {id(customer_name)}")

customer_name = "Cecilia"
print(f"The customer name is {customer_name}")
print(f"Customer name id is {id(customer_name)}")

## String slicing
three_letters = customer_name[0:3:1] # string[start:stop:step]
print(f"The three-letter customer name is {three_letters}")