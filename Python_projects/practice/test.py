def area(length,width): #Defining function with name and parameters (length & width is a special variable)
    print(f"{length * width} SquareFt") #f string is automatically concatenate with string , int, float, decimal,etc.,
    return length*width #return value when they called


def demo(): # It's the main defined to receive and call the function that we need
    house = area(50,20) #Calling area function
    yard = area(40,20) #Calling area function
    farm = area(200,150) #Calling area function
    total = house + yard + farm
    print (f"Your total Sq.Ft is {total}, Thanks and have a great day")
demo() # calling main fuction to show result if we didn't call in output it'll show nothing


#submitted and Locally saved
