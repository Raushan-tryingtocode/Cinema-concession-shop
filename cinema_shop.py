menu = {"POPCORN": 250,
        "NACHOS": 180,
        "COKE": 80,
        "COKE ZERO": 100,
        "THUMSUP": 80,
        "CHICKEN SANDWICH": 150,
        "FRENCH FRIES": 100,
        "CHIPS": 70}


cart = []
total = 0
print("-------------Menu-------------")
for keys, values in menu.items():
    print(f"{keys:19} : {values:.1f}/-")
print("------------------------------")

while True:
    item = input("What you you like to purchase(C to Checkout): ")

    if item.upper() == "C":
        break
    elif item.upper() in menu:
        item = item.upper()
        print(f"Added {item} to your cart")
        cart.append(item)

    else:
        print("Invalid. Please select an item from the Menu")

print("-------------Bill-------------")
for food in cart:
    total += menu.get(food, 0)
    print(f"-{food}-")

print(f"Your total is {total}/-")
print("Thank you")

print("------------------------------")
