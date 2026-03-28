#level2 task 1 : guessing game
import random
sec_num=random.randint(1,100)
while True:
    guess=int(input("enetr a num(1-100)"))
    if guess > sec_num:
              print("too high! try again")
    elif guess < sec_num:
        print("too low try again")
    else:
        print("correct")
        break    