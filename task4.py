def chatbot():
    print("simple chatbot - type 'bye' to exist\n")

    responses = {
        "hello": "Hi! How can I help yo?",
        "how are you":"I'm fine ,thanks",
        "what is your name":"I'm a simple python chatbot!",
        "what can you do":"I can answer basic qusstion",
        "bye":"GoodBye have a nice day!",
        "help": "Try: Hello how are you,bye"
    }
    while True:
        user_input = input("you: ").lower().strip()

        if user_input == "bye":
            print("Bot: ",responses["bye"])
            break
        elif user_input in responses:
            print ("Bot: ",responses[user_input])
        else:
            print("Bot: Sorry,I dont understand that.type help for mor options")
chatbot()