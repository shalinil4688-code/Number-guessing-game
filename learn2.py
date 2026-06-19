def number_guessing_game():
    import random
    num=random.randint(1,100)
    while True:
        try:
            choice=int(input("guess the number between (1-100):"))
            if choice==num:
                print("congrats! you guessed the number")
                break
            elif choice>num:
                print("Your number is too high!")
            elif choice<num:
                print("Your number is too low!")
            else:
                print("invalid number")
        except ValueError:
            print("Invalid character,please enter number between 1 to 100 to play this game!")
number_guessing_game()
    

            
        
