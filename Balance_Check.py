c = float(input("Enter the cost of what you bought: "))
p = float(input("Enter how much you paid: "))
difference = p - c
if difference > 0:
    print("The shop keeper has to give you", difference, "back.")
    
elif difference == 0:
    print("You have paid the exact amount. Bye")
    
elif difference < 0:
    amount_owed = abs(difference)
    print("You paid less than the required amount. You need to pay", amount_owed, "more.")