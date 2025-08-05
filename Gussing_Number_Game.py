import random


def Level():
    while True:
        u_level=input("enter difficulty level \n" \
        "1 : Easy (1--50) \n" \
        "2 : Medium  (1--100)\n" \
        "3 : hard (1--500) \n"
        "4 : Do you want to enter your own range? \n")
        game_level=int(u_level)
        if(game_level==1):
            low, high=1,50
            system_number = random.randint(low, high)
            break
        elif game_level==2:
            low,high=1,100
            system_number = random.randint(low, high)
            break
        elif game_level==3:
            low,high=1,500
            system_number = random.randint(low, high)
            break
        elif game_level==4:
            low=input("From where your range start?")
            high=input("From where your range end?")
            low=int(low)
            high=int(high)
            system_number = random.randint(low, high)
            break
        else:
            print("invalid number")
    
    return low,high,system_number

def doPlayAgain():
        choice=input("Do you want to play again? (y/n)")
        if choice=='y':
            low,high,system_number=Level()
            letsPlay(low,high,system_number)
        else:
            return 

def high_score(attempt):
    try:
        with open("highest_score","r") as file:
            score=int(file.read())
    except FileNotFoundError:
        score=None
    except ValueError:
        score=None
    
    if score is None or attempt < score:
        with open("highest_score","w") as file:
            file.write(str(attempt))
            print(f"🎉 New high score: {attempt} attempts!")
    else:
        print(f"Your attempts: {attempt}. Current high score: {score}")

def letsPlay(low,high,system_number):
    attempt_limit=input("In how many attempt you will guess the number?")
    attempt_limit=int(attempt_limit)
    attempt=0
    while True:   
        if(attempt<attempt_limit):
            try:
                user_number = input(f"Choose and enter any number between {low} and {high}: ")
                u_number = int(user_number)
                
                if(u_number< system_number/2 and (u_number>=low and u_number<=high)):
                    print(f"Too low, try a higher number.")
                    attempt+=1
                    print(f"you have {attempt_limit-attempt} attempt left")
                elif(u_number < system_number and low<=u_number<=high):
                    print("you enter low number. enter high number")
                    attempt+=1
                    print(f"you have {attempt_limit-attempt} attempt left")
                elif(u_number>system_number and (u_number>=low and u_number<=high)):
                    print("too high, enter lower number")
                    attempt+=1
                    print(f"you have {attempt_limit-attempt} attempt left")
                elif u_number==system_number:
                    print(f"Congratulation! you gussed successful in {attempt} attempts")
                    high_score(attempt)
                    doPlayAgain()
                    break
                else:
                    print(f"Invalid input. Please enter a number between {low} and {high}")

            except ValueError:
                print(f"Invalid input. Please enter a number between {low} and {high}")
        else:
            print("You lose, ypu have no attempt left")
            doPlayAgain()
            break

low,high,system_number=Level()
letsPlay(low,high,system_number)


