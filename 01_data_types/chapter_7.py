#Dictionaries
chai_order = dict(type="Masala Chai", size="Large", sugar=2)
print(chai_order)

chai_recipe = {}
chai_recipe["base"] = "Black tea"
chai_recipe["sodium"] = "Melon"
print(chai_recipe)

print(chai_recipe["sodium"])
del chai_recipe["sodium"]
print(chai_recipe)

print(chai_order.keys())
print(chai_order.values())
print(chai_order.items())

size = chai_order.get("sizes", "No size")
print(size)