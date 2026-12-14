menu = {
    "super hero 1": 5,
    "super hero 2": 8,
    "super hero 3": 4,
    "super hero 4": 7,
    "super hero 5": 2
}
print("Welcome to the Supperhero land!")
print("Here is our Superhero:")
for item, price in menu.items():
    print(f"{item}: ${price}")

n = int(input("\nHow many superhearoes would you like to see? "))

total = 0
for i in range(n):
    order = input(f"Enter item {i + 1}: ")
    if order in menu:
        total += menu[order]
        print(f"Added {order} - ${menu[order]}")
    else:
        print(f"Sorry, we don't have {order} on the menu.")
   
print(f"Your total is: ${total}")

most_expensive_item = max(menu, key=menu.get)
cheapest_item = min(menu, key=menu.get)
print(f"The most expensive item on the super heroes is: {most_expensive_item} - ${menu[most_expensive_item]}")
print(f"The cheapest item on the super heroes is: {cheapest_item} - ${menu[cheapest_item]}")