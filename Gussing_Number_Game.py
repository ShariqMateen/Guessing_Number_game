import random

low = 0
high = 100
attempt=0
system_number = random.randint(low, high)
while True:
    try:
        user_number = input(f"Choose and enter any number between {low} and {high}: ")
        u_number = int(user_number)
        attempt+=1
        if(u_number< system_number/2):
            print(f"Too low, try a higher number. You have {high - u_number}")
        elif(u_number < system_number):
            print("you enter low number. enter high number")
        elif(u_number>system_number):
            print("too high, enter lower number")
        else:
            print(f"Congratulation! you gussed successful in {attempt} attempts")
            break
    except:
        print(f"Invalid input. Please enter a number between {low} and {high}")


