#Integers - we can *, -, +, /, %(modulus)
black_tea_grams = 3
ginger_grams = 2
total_grams = black_tea_grams + ginger_grams
print(f"The total grams are: {total_grams}")

### integer true division
milk_liters = 7
people = 4
milk_per_person = milk_liters / people
print(f"The milk per person is {milk_per_person}")

### integer whole division
total_tea_bags = 7
pots = 4
bags_per_pot = total_tea_bags // pots
print(f"The whole value of teabags is {bags_per_pot}")

# Boolean
isBoiling = True #represented as 1
stir_count = 5
total_actions = stir_count + isBoiling #Upcasting
print(f"The total actions is {total_actions}")

milk_present = 0 #This is false
number_of_milks = None #This is false
print(f"I there any milk present: {bool(milk_present)}")
print(f"Number of milks: {bool(number_of_milks)}")

#Logical operations [and, or, not]
### Tea or Coffee = any can be true
### Tea and Biscuits = Both should be true
water_hot = True
milk_added = False
can_serve = water_hot and milk_added # True and false =False
print(f"Can I serve tea: {can_serve}")

#Real numbers [Floats]
ideal_temperature = 95.5
#current_temperature = 95.4999999
current_temperature = 95.4
print(f"Current temperature is {current_temperature}")
print(f"Ideal temperature is {ideal_temperature}")
print(f"The difference is {ideal_temperature - current_temperature}")