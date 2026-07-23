#Lists - Mutable data type
ingredients = ["Water", "Sugar", "Milk"]

#add something to the end
ingredients.append("Ginger")
print(ingredients)

#remove something
ingredients.remove("Sugar")
print(ingredients)

#There are numerous methods on the list object

raw_spice = bytearray("CINNAMON", "utf-8")
print(raw_spice)

raw_spice = raw_spice.replace(b"CINN", b"Ging")
print(raw_spice)