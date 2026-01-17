#Part 1
x = int(input("What's X? "))
y = int(input("What's Y? "))

if x>y:
    print("x is greater than y")
if x<y:
    print("x is less than y")
if x==y:
    print("x is equal to y")


#Part 2 Alter version of Part 1
x = int(input("What's X? "))
y = int(input("What's Y? "))

if x>y:
    print("x is greater than y")

elif x<y: #adds more options (We can add multiple elif if we need)
    print("x is less than y")

else: # default action when nothing else matches.
    print("x is equal to y")


#Part 3
x = int(input("What's X? "))
y = int(input("What's Y? "))

if x != y:
    print("x is not equal to y")
else:
    print("x is eqaul to y")


#Part 4 Alternate version of part 3
x = int(input("What's X? "))
y = int(input("What's Y? "))

if x>y or x<y: #using or condition with if
    print("x is not equal to y")
else:
    print("x is equal to y")


#submitted and Locally saved
"""

    Think of it like a traffic signal:

if → "If the light is green, go."

elif → "Else if the light is yellow, slow down."

else → "Otherwise (red), stop."


"""




