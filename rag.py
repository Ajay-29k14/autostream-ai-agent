import json

with open("knowledge.json") as f:
    kb = json.load(f)

def get_rag_response(query: str) -> str:
    query = query.lower()

    if any(word in query for word in ["price", "pricing", "plan", "cost"]):
        return (
            "Here are our plans:\n\n"
            "Basic Plan: $29/month (10 videos, 720p)\n"
            "Pro Plan: $79/month (Unlimited videos, 4K, AI captions)\n"
        )

    elif "refund" in query:
        return "We do not offer refunds after 7 days."

    elif "support" in query:
        return "24/7 support is available only on the Pro plan."

    return "Let me know what you'd like to know!"