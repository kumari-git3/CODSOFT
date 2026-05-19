import datetime
import random

print("===================================")
print("      CODSOFT AI CHATBOT")
print("===================================")
print("Type 'bye' to exit")
print()

jokes = [
    "Why did the computer go to school? To improve its byte!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? It forgot to close Windows!"
]

quotes = [
    "Success is the sum of small efforts repeated daily.",
    "Believe in yourself and keep going.",
    "Dream big and dare to fail.",
    "Every day is a new opportunity to learn."
]

while True:

    user = input("You: ").lower()

    # Greetings
    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    elif user == "your name":
        print("Bot: I am CodSoft AI Chatbot.")

    # Date and Time
    elif user == "time":
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)

    elif user == "date":
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", current_date)

    # Jokes
    elif user == "joke":
        print("Bot:", random.choice(jokes))

    # Motivational Quotes
    elif user == "motivation":
        print("Bot:", random.choice(quotes))

    # Weather
    elif user == "weather":
        print("Bot: Today's weather is sunny with a chance of happiness!")

    # Calculator
    elif user == "calculator":
        print("Bot: Enter two numbers")

        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))

        print("Choose operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = input("Enter choice (1/2/3/4): ")

        if choice == "1":
            print("Bot: Result =", num1 + num2)

        elif choice == "2":
            print("Bot: Result =", num1 - num2)

        elif choice == "3":
            print("Bot: Result =", num1 * num2)

        elif choice == "4":
            if num2 != 0:
                print("Bot: Result =", num1 / num2)
            else:
                print("Bot: Cannot divide by zero")

        else:
            print("Bot: Invalid choice")

    # Exit
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand.")