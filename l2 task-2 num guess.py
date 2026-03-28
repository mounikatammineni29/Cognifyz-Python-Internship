#level 2 task-2 
import random
def user_guess():
    sec_num=random.randint(1,100)
    guess=0
    print("guess a num")
    while guess!= sec_num:
        guess=int(input("enter your guess"))
        if guess < sec_num:
            print("too low! try again")
        elif guess > sec_num:
           print("too high! try again")
        else: 
           print("you guessed it")
user_guess()
        