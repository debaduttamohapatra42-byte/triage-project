def generate_response(category, action):
    if action == "ESCALATE":
        return "Issue escalated to human support."

    responses = {
        "billing": "Check billing section.",
        "account": "Try password reset.",
        "technical": "Restart the app.",
        "general": "Support will contact you."
    }

    return responses.get(category, "Support will contact you.")