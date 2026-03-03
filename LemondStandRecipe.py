sweetness = 2
ice = 3
Lemonds = 5
price = 1.25
def recipe():
    global ice,sweetness,price,Lemonds
    try:
        print(f"Your current recipe is {sweetness} sugar, {ice} ice, {Lemonds} lemonds and cost {price} dollars")
        Recipe1 = (input("Would you like to change your recipe(Y/N): "))
        if Recipe1 == "Y":
            sweetness = float(input("How much of your sugar is in your lemonade(Max 10 items total): "))
            ice = float(input("How much Ice in your lemonade(Max 10 items total): "))
            Lemonds = float(input("How much Lemonds are in your lemonade(Max 10 items total): "))
            price = float(input("What is the cost of your lemonade: "))
            print(f"You have changed your recipe price to {price}")
    except ValueError:
        print("Invalid awnser. Try again")
def recipeStats():
    return {
        "sweetness": sweetness,
        "ice": ice,
        "lemonds": Lemonds,
        "price": price
    }