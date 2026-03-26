import random
secret_number = random.randint(1,100)

guess = None 
while guess != secret_number:
    guess = int(input("Guess a number between 1 aand 100:"))

    if guess > secret_number:
        print("it too high")
    if guess < secret_number:
        print("it too low")
    else :
        print("You got it")