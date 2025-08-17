import random

low=1
high=10

answer = random.randint(low,high)
guesses=0
is_running= True

print("Pyhton Nu,ber Guessing game")
print(f"Select a Number Between {low} and {high}")

while is_running:
    
    guess=input("Enter Your guess:")

    if guess.isdigit():
        guess=int(guess)
        guesses+=1

        if guess<low or guess>high:
            print("The Number is out of Range")
            print(f"Please select a Number Between {low} and {high}")
        elif guess<answer:
            print("Too low! Try Again")
        elif guess>answer:
            print("Too High! Try Again")
        else:
            print(f"CORRECT! The Answer is {answer}")
            print(f"Number Of Guesses {guesses}")
            is_running=False
    else:
        print("Invalid Guess")
        print(f"Please Select a Number Between {low} and {high}")





