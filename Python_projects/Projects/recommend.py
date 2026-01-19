def main():
    difficulty = input("Hard or Easy ").title()
    if not (difficulty == "Hard" or difficulty == "Easy"): 
            print ("Enter a valid difficulty level")
            return

    player = input("Singleplayer or Multiplayer ").title()
    if not (player == "Singleplayer" or player == "Multiplayer"):
            print("Enter a valid player")
            return

    if difficulty == "Hard" and player == "Singleplayer":
        recommend ("God of War")
    elif difficulty == "Hard" and player == "Multiplayer":
            recommend("PUBG-PC")
    elif difficulty == "Easy" and player == "Singleplayer":
        recommend ("Ben 10")
    else:
        recommend ("Mini-Militia")


def recommend(game):
      print(f' You might like {game}')

main()



