

def tip_calc():
    tip_percent=float(input("Enter tip Percentage (%): "))
    bill_dollars = float(input("Enter the Bill amount ($):"))
    tip_amount=tip_percent*bill_dollars/100 
    print(f"Your Tip should be ${tip_amount}")
    print(f"Your Total Bill should be ${tip_amount+bill_dollars}")


tip_calc()
