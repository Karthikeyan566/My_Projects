emoticon = "\N{slightly smiling face}" #Decl variable with emoticon unicode text

def main(): #Defining func
    global emoticon # making emoticon to access globally
    say("hello there") #PASSING ARGUMENTS
    emoticon = "\N{smiling face with sunglasses}" #Updating Emoticon unicode text
    say("how you doing?") #PASSING ARGUMENTS

def say(text): #Def func with vari
    print(f"{text} {emoticon}") #printing passed arugument with updated emoticon

main()

#submitted and Locally saved
