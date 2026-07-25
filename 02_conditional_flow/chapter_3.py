import locale

locale.setlocale(locale.LC_ALL, '')
# print(locale.currency(1235.20, grouping=True))
# print(locale.currency(1235.20, grouping=False))

available_tea = {"small":15, "medium":30, "large":60}

user_order = input("What size would you like? ").strip().lower()

if user_order in available_tea.keys():
    print(f"The price for {user_order} tea cup is: {locale.currency(available_tea[user_order], grouping=True)}")
else:
    print(f"Unknown tea cup size")