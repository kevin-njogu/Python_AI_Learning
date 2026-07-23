#Sets - they hold multiple items which should all be unique

#Creating unions
spices_1 = {"cardamom", "ginger", "cinnamon"}
spices_2 = {"cloves", "black pepper", "ginger"}
all_spices = spices_1 | spices_2
print(all_spices) #Since ginger appears both spices objects only one will be picked in the union

common_spices = spices_1 & spices_2
print(common_spices) #Will print only ginger

only_on_spice1 = spices_1 - spices_2
print(only_on_spice1) 