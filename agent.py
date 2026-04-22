from typing import TypedDict
from intent import detect_intent
from rag import get_rag_response
from tools import mock_lead_capture

class AgentState(TypedDict):
    user_input: str
    intent: str
    name: str
    email: str
    platform: str
    stage: str


def agent_step(state: AgentState) -> AgentState:
    user_input = state["user_input"]

    # Detect intent
    intent = detect_intent(user_input)
    state["intent"] = intent

    # Greeting
    if intent == "greeting":
        print("Bot: Hello! How can I help you today?")
        return state

    # Inquiry → RAG
    if intent == "inquiry":
        response = get_rag_response(user_input)
        print(f"Bot: {response}")
        return state

    # High intent → start lead flow
    if intent == "high_intent" or state["stage"] != "":
        return handle_lead_flow(state)

    print("Bot: I'm not sure I understood. Can you rephrase?")
    return state

def handle_lead_flow(state):

    # Ask Name
    if not state["name"]:
        print("Bot: Great! Can I have your name?")
        state["name"] = input("You: ")

    # Ask Email
    if not state["email"]:
        print("Bot: Please provide your email.")
        state["email"] = input("You: ")

    # Ask Platform
    if not state["platform"]:
        print("Bot: Which platform do you create content on? (YouTube/Instagram/etc.)")
        state["platform"] = input("You: ")

        # Call tool ONLY after all collected
        from tools import mock_lead_capture
        mock_lead_capture(
            state["name"],
            state["email"],
            state["platform"]
        )

        print("Bot: Thanks! Our team will reach out to you soon 🚀")

    return state

