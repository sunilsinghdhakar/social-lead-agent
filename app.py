import json

# Load knowledge base
with open("knowledge_base.json") as f:
    kb = json.load(f)

# ---------------------------
# Intent Detection
# ---------------------------
def detect_intent(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "greeting"

    if any(word in user_input for word in ["buy", "subscribe", "try", "want"]):
        return "high_intent"

    if any(word in user_input for word in ["price", "pricing", "plan", "cost"]):
        return "pricing"

    return "general"

# ---------------------------
# RAG
# ---------------------------
def get_pricing_info():
    return f"""
Basic Plan: {kb['pricing']['basic']['price']} - {kb['pricing']['basic']['videos']} - {kb['pricing']['basic']['resolution']}

Pro Plan: {kb['pricing']['pro']['price']} - {kb['pricing']['pro']['videos']} - {kb['pricing']['pro']['resolution']} with AI captions
"""

# ---------------------------
# Tool
# ---------------------------
def mock_lead_capture(name, email, platform):
    print(f"\n✅ Lead captured successfully: {name}, {email}, {platform}\n")

# ---------------------------
# Agent
# ---------------------------
def run_agent():
    print("🤖 AutoStream Agent: Hello! Ask me anything.")

    lead_data = {}
    collecting = False

    while True:
        user_input = input("You: ")
        intent = detect_intent(user_input)

        if intent == "greeting":
            print("Agent: Hi! How can I help you today?")

        elif intent == "pricing":
            print("Agent:", get_pricing_info())

        elif intent == "high_intent":
            print("Agent: Great! Let's get you started 🚀")
            collecting = True

        if collecting:
            name = input("Enter your name: ")
            email = input("Enter your email: ")
            platform = input("Your platform: ")

            mock_lead_capture(name, email, platform)

            print("Agent: You're successfully registered! 🎉")
            break

        else:
            print("Agent: Can you clarify your request?")

if __name__ == "__main__":
    run_agent()