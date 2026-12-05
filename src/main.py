
from chatbot import PyChat


def main():
    bot = PyChat()

    print("======================")
    print("          A1.0        ")
    print("     Version 0.1.0    ")
    print("======================")
    print("Type 'exit' to quit.\n")

    while True:
        message = input("You: ")

        if message.lower() == "exit":
            print("PyChat: Goodbye!")
            break

        bot.memory.extract(message)

        bot.remember("user", message)

        response = bot.get_response(message)

        bot.remember("assistant", response)

        print("PyChat:", response)


if __name__ == "__main__":
    main()
