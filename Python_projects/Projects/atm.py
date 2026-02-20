def main():
    balance = 1000

    print(" Welcome to Python Bank! ")
    while True:
        print("\n--ATM Menu--")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw")
        print("4. Exit")

        
        try:
            choice = int(input(f"\nChoose an Option 1, 2, 3 or 4: "))
        except ValueError:
            print(f"\n Error, Choose the choice in number")
            continue 
            #Skipping all lines below by using "continue" to counter unwanted errors
            

        if choice == 1:
            print(f"\nYour current Balance is {balance}")

        elif choice == 3:
            try:
                withdraw = int(input("\nEnter your Amount to Withdraw: "))
                if withdraw > balance:

                    print(f"\nInsufficient Funds")
                    print(f"Current Balance is {balance}\n")
                    
                else:
                        
                        print(f"\nCurrent Balance is {balance}")
                        balance = balance - withdraw
                        print(f"""
____________________________________
Cash withdrawed,
Current Balance is {balance}
____________________________________
""")
                
            except ValueError:
                print(f"\n Error, Enter the Amount in Value")

        elif choice == 4:
            print("\nThank you for using python bank, Have a greatday\n")
            break

        elif choice == 2:
            print("Deposit section")
            try:
                deposit = int(input (f"enter your amount to deposit: "))
                balance = deposit + balance
                print(f"""
_____________________________________
Your Amount has been deposited,
current balance is {balance} 
_____________________________________
""")
                
            except ValueError:
                print(f"\n Error, Enter the Amount in Value")

            
        else:
            print("Invalid choice, please pick 1, 2, 3 or 4 ")

main()
