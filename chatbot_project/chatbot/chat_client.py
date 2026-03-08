"""
Terminal Chat Client
Allows user to interact with the chatbot

Author: Kevin Chemutai
"""

from chatbot_logic import create_chatbot


def main():
    bot = create_chatbot()

    print("\nChatbot is ready! Type 'exit' to stop.\n")

    while True:
        user_input = input("User: ")

        if user_input.lower() == "exit":
            print("Bot: Goodbye!")
            break

        response = bot.get_response(user_input)

        print("Bot:", response)


if __name__ == "__main__":
    main()