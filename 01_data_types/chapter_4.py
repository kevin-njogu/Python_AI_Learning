#Tuples - immutable
spices = ("Ginger", "BlackPepper", "Cinammon", "Royco")

#Tuple unpacking
(spice1, spice2, spice3, spice4) = spices
print(f"All the spices are {spice1}, {spice2}, {spice3}, {spice4}")

#Variable swapping enabled by tuples behind the scenes
user1, user2 = "Calvin", "Vybes"
user1, user2 = user2, user1
print(f"User one is: {user1} and user two is: {user2}")

#Membership test
print(f"Is Ginger in spices ? {'Ginger' in spices}")
