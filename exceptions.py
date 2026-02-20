def main():
    while True: #Looping until statement is true
        try:
            x = int(input("Enter is x value? ")) #try contains code that might cause an error.
            print(f"X value is {x}")
        except ValueError:
            # pass ; replacing print with pass wil loop again and again to get int value or any assigned value
            print("Entered x is not a integer") #except to counter ValueError, defines what to do if that error (exception) happens.


        else:
                break
            
main()

    
 