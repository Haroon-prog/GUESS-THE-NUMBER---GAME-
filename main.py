import random

print("WELCOME TO THE GUESS THE NUMBER GAME1\n")
print("Generating the Random number for you 😁\n")
print("HINT: the number will be from 0 to 100")
randnum=random.randrange(1,101)
#print(randnum) 

guessednum=int(input("Guess the Random Number "))
attempts=1


#print(guessednum)
while randnum!=guessednum:
  
    if guessednum<randnum:
        print("Too low!, Try again\n")
    else:
        print("Too High!, Try again\n")

    attempts+=1
    guessednum=int(input("Guess the Random Number "))

print("\n\nCONGRATS! you gussed the correct number 🎉🎊🥳")
if attempts==1:
    print("Excellent , you have done it in one shot!!!!")

print(f"attempt taken : {attempts}")
