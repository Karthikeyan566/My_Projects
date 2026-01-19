#Entry Hall
import random
def entry_hall():
   print("\nYou are standing in a dark hallway. There is a door to the left and a door to the right.\n")
   Options = input("Choose wisely right or left: ").lower()

   if Options == "right" :
      print("You head towards the Dungeon.\n")
      dungeon()

   elif Options == "left" :
      print("\nYou head towards the Kitchen.\n")
      kitchen()

   else:
      print("You are confused and stand still.\n")
      return entry_hall()



def kitchen():
   print("You walk into a dusty kitchen. There is a giant rat eating cheese on the table.\n")
   choose = (input("Do you want feed the rat or run? \n")).lower()

   if choose == "feed":
        print("\nThe rat shares its cheese with you. You win!")
        print("You got piece of paper\n")
        paper = input("open it!!! ").lower()

        if paper == "open":
            print("Take this code:1324 \nI'm sending you to dungeon ")
            return dungeon()

   elif choose == "run":
        return entry_hall()

   else:
       print("The rat bites you. Game Over.")



#Dungeon with chest
def dungeon():
   print ("Guard seen you Hey, you're not allowed here")
   player = input("FLEE OR FIGHT? ").lower()
   if player == "flee":
       return entry_hall()
   elif player == "fight":
       print ("How Dare!!! Let's Fight\n")
       return guard_fight()
       
#Fight with guard
def guard_fight():
   option = ["sword", "bow", "shield"]
   player_option = input(f'Choose the weapon{option}').lower()
   guard_option = random.choice(option)
   print (f'The guard choose {guard_option} to fight you back')

   if (player_option == "sword" and guard_option == "bow") or \
      (player_option == "bow" and guard_option == "shield") or \
      (player_option == "shield" and guard_option == "sword"):
      print("You struck the guard-down, your path is clear to go\n")

      print("\nYou see a chest with a keypad. It requires a 4-digit code\n")
      code = input("Enter your 4-digit code: ")

      if code == "1324":
       print("\nWear the crown from chest, YOU WON")

#replay section
       replay = input("Do you want to PLAYAGAIN? (Yes/No) ").lower()
       if replay == "yes":
        print("It's a Great Choice, LET'S BEGIN THE ADVENTURE AGAIN")
        return entry_hall()

#ENDING UP THE GAME
       else:
           print("Such a great play, see you soon")

      else:
       print("\nWRONG CODE. The dungeon guards chase you out!\n")
       return entry_hall()
#tie game
   elif player_option == guard_option:
         print("It's a tie!, Try again")
         return guard_fight()
#lose the match
   else:
       print("The guard defeats you!, run back to Entry_hall")
       return entry_hall()



entry_hall()
