print("Choose an operation")
print("1 - Add")
print("2 - Subract")
print("3 - Multiply")
print("4 - Divide")
print("Choose an input")
option = int(input("Choose an Opearation "))
result=0
if(option in [1,2,3,4]):
    num1=float(input("Enter First Number "))
    num2=float(input("Enter Second Number "))

    if (option==1):
        result=num1+num2
    elif (option==2):
        result=num1-num2
    elif (option==3):
        result=num1*num2
    elif (option==4):
        result=num1/num2
else:
    print("Invalid Input")

print(f"Result of the Operations is {result}")