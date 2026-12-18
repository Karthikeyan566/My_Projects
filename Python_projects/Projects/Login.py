"""Password attempts
Build the Login Attempt Monitor mini-project described above."""

passw = "Admin321"
attempt = 3

while attempt > 0:
    user_pass = input("Enter you password: ")
    if user_pass != passw:
        attempt -= 1
        print(f"Incorrect password! Attempts left: {attempt}")
    else:
        print("Successfully Logged In")
        break
if attempt == 0:
            print("Account Locked, Contact Admin")
