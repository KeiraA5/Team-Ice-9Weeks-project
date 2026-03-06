from customer import Customer
from LemondStandRecipe import recipe
from LemondStandRecipe import recipeStats
from TipJar import TipAdd
import random
from time import sleep
dayCount = "On"
mainloop = 0
gameloop = 0
money = 75
Ice = 10
Lemonds = 10
Sugar = 10
days = 1
income = 0
Jar = 0
maxCustomers = 0
while gameloop == 0:
    if days <= 8:
        print(f"It is currently day {days}")
    else:
        print("You have finshed the game with out going bankrupt. Good Job!")
    try:
        gamemode = int(input("Chose a mode. 1[Easy] 2[Normal] 3[Hard] 4[Demon]"))
        if gamemode == 1:
            money = 600
            print("Easy mode. +400$")
            gameloop = 1
        elif gamemode == 2:
            money = 175
            print("Normal mode. +175$")
            gameloop = 1
        elif gamemode == 3:
            money = 125
            print("Hard mode. +125")
            gameloop = 1
        elif gamemode == 4:
            money = 75
            print("Demon mode.(: +75")
            gameloop = 1
        elif gamemode < 4 or gamemode > 1:
            print("Invalid answer. Try again")
            continue
    except ValueError:
        print("Invalid answer. Try again")
while mainloop == 0:
    if days == 7:
        print("You have gotten to day 7 congrats!")
        mainloop = 1
        break
    try:
        choices = int(input("1[Buy Items] 2[Play] 3[End Game] 4[Recipe]: ")) #Play code is not here that is in a differnt file
    except ValueError:
        print("Invaild answer. Try again")
        continue
    if choices == 4:
        recipe()
    if choices == 3:
        print("Game ended")
        mainloop = 1
    elif choices > 4 or choices < 1:
        print("Invaild answer. Try again")
    elif choices == 1:
        if money >= 0:
            try: 
                ItemsChoice = int(input("1[Ice] 2[Lemonds] 3[Sugar] 4[Upgrades]"))
                if ItemsChoice > 4 or ItemsChoice < 1:
                    print('Invaild answer. Try again')
                if ItemsChoice == 1:
                    count = int(input("How much items do you want(2$ : 5 Ice): "))
                    while count > 0:
                        if money < count or 0:
                            print("You don't have enough money!")
                            count = 0
                        else:
                            count -= 1
                            money -= 2
                            Ice += 5
                    else:
                        print("Your money is now at: ",money)
                        print("Your Ice is now at: ",Ice)
                elif ItemsChoice == 2:
                    count = int(input("How much items do you want(2$ : 5 Lemonds): "))
                    while count > 0:
                        if money < count or 0:
                            print("You don't have enough money!")
                            count = 0
                        else:
                            count -= 1
                            money -= 2
                            Lemonds += 5
                    else:
                        print("Your money is now at: ",money)
                        print("Your Lemonds is now at: ",Lemonds)
                elif ItemsChoice == 3:
                    count = int(input("How much items do you want(2$ : 5 ): "))
                    while count > 0:
                        if money < count or 0:
                            print("You don't have enough money!")
                            count = 0
                        else:
                            count -= 1
                            money -= 2
                            Sugar += 5
                    else:
                        print("Your money is now at: ",money)
                        print("Your Sugar is now at: ",Sugar)
                elif ItemsChoice == 4:
                    Tip = input("Would you like to buy a TIP JAR for 500$(Y/N): ")
                    if Tip == "Y":
                        if money >= 500:
                            print("You have baught the tip jar.")
                            Jar = 1
                            money -= 500
                if money <= 0:
                    print("You went bankrupt")
                    mainloop = 1

            except ValueError:
                print("Invaild answer. Try again")
    elif choices == 2:
        if Sugar < 1:
            print("You don't have enough sugar to start the day.")
            continue
        else:
            if Lemonds < 1:
                print("You don't have enough lemons to start the day.")
                continue
            else:
                if Ice < 1:
                    print("You don't have enough ice to start the day.")
                    continue
                else:
                    try:
                        start = input("Would you like to start the day (Y/N): ")
                    except ValueError:
                        print("Invaild answer. Try again")
                    if start == 'Y':
                        print("Starting game")
                        dayCount = 1
                        while dayCount == 1:
                            TipIncome = TipAdd(Jar)
                            customers = []
                            for i in range(0,4):
                                customers.append(Customer())
                            if customers[0].get_customer_attributes()["price"] >= recipeStats()["price"]:
                                if customers[0].get_customer_attributes()["sweetness"] >= recipeStats()["sweetness"]:
                                    if customers[0].get_customer_attributes()["Ice"] >= recipeStats()["ice"]:
                                            print("A customer has baught your lemonade.✅")
                                            income += recipeStats()["price"]
                                    else:
                                        print("customer thinks your lemonade is to cold❌")
                                else:
                                    print("A customer thinks your lemonade is to sweet❌")
                            elif customers[0].get_customer_attributes()["sweetness"] < recipeStats()["sweetness"]:
                                print("A customer thinks your lemonade is not sweet enough❌")
                            elif customers[0].get_customer_attributes()["Ice"] < recipeStats()["ice"]:
                                print("A customer thinks your lemonade is not cold enough❌")

                            else:
                                print("A customer thinks your lemonade is too expensive❌")
                            Ice -= 1
                            Lemonds -= 1
                            Sugar -= 1
                            sleep(random.random()*0.2)
                            if Ice < 1 :
                                print("Day",days," has ended, you made: ",income," dollars")
                                if Jar == 1:
                                    print(f"You made {TipIncome} dollars from the tip jar")
                                money += income + TipIncome
                                income = 0
                                days += 1
                                dayCount = 0
                                break
                            elif Lemonds < 1 :
                                print("Day",days," has ended, you made: ",income," dollars")
                                if Jar == 1:
                                    print(f"You made {TipIncome} dollars from the tip jar")
                                money += income + TipIncome
                                income = 0
                                days += 1
                                dayCount = 0
                                break
                            elif Sugar < 1 :
                                print("Day",days," has ended, you made: ",income," dollars")
                                if Jar == 1:
                                    print(f"You made {TipIncome} dollars from the tip jar")
                                money += income + TipIncome
                                income = 0
                                days += 1
                                dayCount = 0
                                break

                    else:
                        continue