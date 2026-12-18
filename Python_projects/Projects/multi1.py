"""Multiplication table function
Create a function called multiplication_table()"""

"""def main():
    num = int(input("Enter the Table Value: "))
    for i in range(1, 11):
        final = num * i
        print(f"{num}x{i}={final}")
main()"""

def man():
    num = int(input("Enter the Table Value: "))
    start = int(input("Enter the Start Value: "))
    end = int(input("Enter the End Value: "))
    for i in range(start, end + 1):
        final = num * i
        print(f"{num}x{i}={final}")
man()