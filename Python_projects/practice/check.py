import random
#Heads or Tails

def coin():
    ask = input("HEADS OR TAILS? ").lower()
    sides = ["Heads", "Tails"]
    spin = random.choice(sides)
    print (spin)

coin()
