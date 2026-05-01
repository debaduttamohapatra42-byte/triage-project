import json

with open("keywords.json") as f:
    KEYWORDS = json.load(f)

def classify_issue(text):
    text = text.lower()

    for category, words in KEYWORDS.items():
        for word in words:
            if word in text:
                return category

    return "general"