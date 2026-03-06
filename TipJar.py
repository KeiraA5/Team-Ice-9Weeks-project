
import random
def TipAdd(Jar):
    TipIncome = 0
    if Jar == 1:
        AddTip = random.randint(0,10)
        TipIncome += AddTip
        if AddTip > 0:
            print(f"A customer has tipped you {AddTip}$ 🪙")
    return TipIncome