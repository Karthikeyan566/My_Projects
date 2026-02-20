
import random
def passgen():
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    num = "1234567890"
    symbols ="@#!$&*?"

#using random.choice function to pick letters randomly 
    char1 = random.choice(lower)
    char2 = random.choice(upper)
    char3 = random.choice(num)
    char4 = random.choice(symbols)

    blend = char1 + char2 + char3 + char4

    char5 = random.choice(blend)
    char6 = random.choice(blend)
    char7 = random.choice(blend)
    char8 = random.choice(blend)
    

    print(f'Your password is: {char1 + char2 + char3 + char4 + char5 + char6 + char7 + char8}')

def regen():
    replay = (input("Do yo want to regenerate password again, YES or NO: ")).lower()
    if replay == "yes":
        return passgen()
    else:
        print("Thank you for using PassGen, Have a great-day!")

passgen()
regen()