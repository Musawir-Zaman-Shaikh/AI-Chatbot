message_count = 0


def print_welcome_message():
    """
    This function prints a welcome message when the chatbot starts.
    It runs only once, right before the main loop begins.
    """
    print("=" * 50)
    print(" Welcome to RuleBot - Your Simple AI Chatbot!")
    print("=" * 50)
    print("You can say hello, ask me questions, or type 'bye',")
    print("'exit', or 'quit' to end the conversation.\n")


def print_goodbye_message():
    """
    This function prints a goodbye message when the user decides
    to exit the chatbot. It also displays the total number of
    messages exchanged during the session (bonus feature).
    """
    print("\nRuleBot: Goodbye! It was nice chatting with you. Take care!")
    print(f"RuleBot: We exchanged {message_count} message(s) in this session.")
    print("=" * 50)


def get_bot_response(user_input):
    """
    This function takes the user's message (already lowercased)
    and decides what response to give back, using if-elif-else
    conditions. This is the "brain" of the rule-based chatbot.
    """

    # ---- GREETING RESPONSES ----
    # We check if any greeting word is present in the user's message.
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hello there! How can I help you today?"

    # ---- QUESTIONS ABOUT THE BOT'S NAME ----
    elif "your name" in user_input:
        return "My name is RuleBot. I'm a simple rule-based chatbot!"

    # ---- QUESTIONS ABOUT HOW THE BOT IS FEELING ----
    elif "how are you" in user_input:
        return "I'm just a program, so I don't have feelings, but I'm running perfectly. Thanks for asking!"

    # ---- QUESTIONS ABOUT WHAT THE BOT CAN DO ----
    elif "what can you do" in user_input:
        return ("I can chat with you about simple topics, answer basic questions, "
                "and greet you. I work using if-elif-else rules, not real intelligence!")

    # ---- QUESTIONS ABOUT WHO CREATED THE BOT ----
    elif "who created you" in user_input or "who made you" in user_input:
        return "I was created by an intern learning Python and AI basics, as part of an internship project."

    # ---- QUESTIONS ABOUT AI ----
    elif "what is ai" in user_input or "what is artificial intelligence" in user_input:
        return ("AI stands for Artificial Intelligence. It means making computers "
                "perform tasks that usually need human intelligence, like understanding "
                "language, recognizing images, or making decisions.")

    # ---- BONUS: A FEW EXTRA VOCABULARY / PERSONALITY RESPONSES ----
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome! Happy to help."

    elif "your age" in user_input or "how old are you" in user_input:
        return "I don't have an age. I was just written in a Python file!"

    elif "help" in user_input:
        return "Sure! Try asking me things like 'What is your name?' or 'What is AI?'."

    elif "joke" in user_input:
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    # ---- DEFAULT RESPONSE FOR UNKNOWN INPUT ----
    else:
        return "Sorry, I don't understand that. Could you try asking something else?"


def run_chatbot():
    """
    This is the main function that runs the chatbot loop.
    It keeps asking the user for input until they type an
    exit command like 'bye', 'exit', or 'quit'.
    """

    # We need to modify the global message_count variable inside this function.
    global message_count

    # Step 1: Show the welcome message once, before the loop starts.
    print_welcome_message()

    # Step 2: Start an infinite loop that keeps the conversation going.
    # The loop only stops when we explicitly 'break' out of it.
    while True:

        # Step 3: Get input from the user.
        user_input = input("You: ")

        # Step 4: Convert the input to lowercase so that
        # "Hello", "HELLO", and "hello" are all treated the same way.
        user_input = user_input.lower().strip()

        # Step 5: Increase the message counter every time the user sends a message.
        message_count += 1

        # Step 6: Check if the user wants to exit the chat.
        if user_input in ["bye", "exit", "quit"]:
            # Show the goodbye message and break out of the while loop.
            print_goodbye_message()
            break

        # Step 7: If it's not an exit command, ignore empty input.
        elif user_input == "":
            print("RuleBot: Please type something so I can respond!")
            continue

        # Step 8: Otherwise, get a response from our rule-based brain
        # and print it to the screen.
        else:
            response = get_bot_response(user_input)
            print(f"RuleBot: {response}")


# This special check makes sure the chatbot only runs when this file
# is executed directly (not when it is imported into another file).
if __name__ == "__main__":
    run_chatbot()
