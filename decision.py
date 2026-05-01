def decide_action(category, text):
    text = text.lower()

    if "hack" in text or "breach" in text:
        return "ESCALATE"

    if category in ["billing", "account", "technical"]:
        return "AUTO_REPLY"

    return "ESCALATE"