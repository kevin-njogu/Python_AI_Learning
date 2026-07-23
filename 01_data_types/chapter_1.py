# Immutable - The ID changes hence the value in memory is never changed, you only change the reference
sugar_amount = 2
print(f"Initial sugar amount is: {sugar_amount}")
print(f"Initial sugar ID: {id(sugar_amount)}")

sugar_amount = 12
print(f"New sugar amount is: {sugar_amount}")
print(f"New sugar ID: {id(sugar_amount)}")


# Mutable - The ID never changes hence the value in memory is actually changed
spice_mix = set()
print(f"Initial spice mix id: {id(spice_mix)}")
spice_mix.add("Black Pepper")
spice_mix.add("Paprika")
print(f"New spice mix id: {id(spice_mix)}")
