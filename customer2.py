def Customer2():
    global customers, recipeStats
    if customers[0].get_customer_attributes()["sweetness"] > recipeStats()["sweetness"]:
                            if customers[0].get_customer_attributes()["Ice"] > recipeStats()["ice"]:
                                    print("A customer has baught your lemonade")
                                    income += recipeStats()["price"]
                            else:
                                print("Customer thinks your lemonade is to cold")
    elif customers[0].get_customer_attributes()["sweetness"] < recipeStats()["sweetness"]:
                            print("A customer thinks your lemonade is not sweet enough")
    elif customers[0].get_customer_attributes()["Ice"] < recipeStats()["ice"]:
                            print("A customer thinks your lemonade is not cold enough")