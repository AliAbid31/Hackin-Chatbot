from chatbot import Chatbot


def main():
    bot = Chatbot()
    print("🤖 HackBot is ready ! 'quit' to exit, 'reset' to clear memory.")

    while True:
        user_input = input("You > ").strip()

        if not user_input:
            continue
        if user_input.lower() == "quit":
            print("See you later !")
            break
        if user_input.lower() == "reset":
            bot.reset()
            print("🧹 Memory cleared.")
            continue

        print("Bot >", bot.chat(user_input))


if __name__ == "__main__":
    main()