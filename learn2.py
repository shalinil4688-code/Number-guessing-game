import random
num=random.randint(1,100)
while True:
    choice=int(input("guess the number between (1-100):"))
    if choice==num:
        print("congrats! you guessed the number")
        break
    elif choice>num:
        print("too high!")
    elif choice<num:
        print("too low!")
    else:
        print("invalid number")
