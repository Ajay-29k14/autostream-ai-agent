def detect_intent(user_input: str) -> str:
    user_input = user_input.lower()

    # 🔥 HIGH INTENT FIRST (priority)
    if any(x in user_input for x in ["buy", "subscribe", "start", "want", "try"]):
        return "high_intent"

    # Greeting
    elif any(x in user_input for x in ["hi", "hello", "hey"]):
        return "greeting"

    # Inquiry
    elif any(x in user_input for x in ["price", "pricing", "plan", "cost"]):
        return "inquiry"

    return "unknown"