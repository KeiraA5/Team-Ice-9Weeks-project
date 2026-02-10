def recipe():
    global ice,sweetness,price
    Recipe1 = (input("Would you like to change your recipe(Y/N): "))
    if Recipe1 == "Y":
        sweetness = float(input("How much of your sugar is in your lemonade: "))
        ice = float(input("How much Ice in your lemonade: "))
        price = float(input("What is the cost of your lemonade: "))
        print(f"You have changed your recipe price to {price}")
def recipeStats():
    return {
        "sweetness": sweetness,
        "ice": ice,
        "price": price
    }