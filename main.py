print("Hello! How are you 😊?")

while True:
    mood = input("How are you feeling today? (happy/sad/ok): ").lower()

    if mood == "happy":
        print("I am glad to hear that you are happy 😁")
    elif mood == "sad":
        print("Oh! I hope after some time you feel nice ❤️")
    else:
        print("Thanks for telling me 😊")

    choice = input("Do you want to continue? (yes/no): ").lower()

    if choice == "no":
        print("Bye Bye! Have a nice day 🙌")
        break
