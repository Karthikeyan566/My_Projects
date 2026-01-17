name = input("Enter the name to find location? ").lower()



match name:   #matching one variable with multiple values that y we use match & Case Condition
    case "karthi" | "kowshi": # with the help of | symbol we can compact the code
        print("Mangalapuram")
    case "jack":
        print("Jamica")
    case "dora":
        print("Jamica")
    case "ronin":
        print("Kathmandu")
    case _: #here _ (underscore) denote input beyond the list like else statement
        print("No match Found in database")
