mainloop = 0
money = 75
Ice = 10
Lemonds = 10
Cups = 10
while mainloop == 0:
    choices = int(input("1[Buy Items] 2[Play] 3[End Game]: "))
    if choices == 3:
        print("Game ended")
        mainloop = 1
    elif choices > 3 or choices < 1:
        print("Invaild answer. Try again")
    else:
        if money >= 0:
            ItemsChoice = int(input("1[Ice] 2[Lemonds] 3[Cups]"))
            if ItemsChoice == 1:
                count = int(input("How much items do you want: "))
                while count > 0:
                    if money < count or 0:
                        print("You don't have enough money!")
                        count = 0
                    else:
                        count -= 1
                        money -= 1
                        Ice += 1
                else:
                    print("Your money is now at: ",money)
                    print("Your Ice is now at: ",Ice)
            elif ItemsChoice == 2:
                count = int(input("How much items do you want: "))
                while count > 0:
                    if money < count or 0:
                        print("You don't have enough money!")
                        count = 0
                    else:
                        count -= 1
                        money -= 1
                        Lemonds += 1
                else:
                    print("Your money is now at: ",money)
                    print("Your Lemonds is now at: ",Lemonds)
            elif ItemsChoice == 3:
                count = int(input("How much items do you want: "))
                while count > 0:
                    if money < count or 0:
                        print("You don't have enough money!")
                        count = 0
                    else:
                        count -= 1
                        money -= 1
                        Cups += 1
                else:
                    print("Your money is now at: ",money)
                    print("Your Cups is now at: ",Cups)
