from agent import agent_step

def main():
    state = {
        "user_input": "",
        "intent": "",
        "name": "",
        "email": "",
        "platform": "",
        "stage": ""
    }

    print("🤖 AutoStream AI Agent (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        state["user_input"] = user_input
        state = agent_step(state)


if __name__ == "__main__":
    main()