print("HEY THERE WELCOME IM YOUR CHATBOT")
print("TO EXIT OUT GIVE 'bye' PROMPT")

while True:  
    try:
        num1 = input("HEY HOW CAN I HELP YOU: ").lower()
        
        if num1 == "hi":
            print("HI THERE, HOW WAS YOUR DAY?")
        elif num1 == "bye":
            print("BYE SEE YOU AGAIN HAVE A NICE DAY")
            break
        elif num1 == "what is you are name":
            print("Myself Zlazo, I'm a chatbot. My work is to assist you")
        else:
            print("SORRY, SOMETHING WENT WRONG")
    
    except ValueError:
        print("ENTER THE RIGHT RESPONSE")
