Series = ["Ben10", " avatar: the last airbender", "money heist", " Jackie chan Adventures", " Power rangers", "dark ", " stranger things "]
#Creating variable with string lists (Shows)


def main(): #Def Function

        clear_view = [] #Creating variable with empty list
        for show in Series: # Using for loop to define show is available in Shows, here show is variable it'll be defined automatically by python
            clear_view.append(show.strip().title()) #Inserting string into clear_view

        print(', '.join(clear_view)) #joining elements into string #Printing and joining strings with comma and empty space
"""
.join() Take the items out of the box, line them up, and show them as one sentence(which must be strings)
' ' Separates them with the delimiter you chose (',' = comma) """

main() # Calling func

#submitted and Locally saved