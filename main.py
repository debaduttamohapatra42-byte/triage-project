from classifier import classify_issue
from decision import decide_action
from responder import generate_response
from utils import save_to_csv

def process_ticket(ticket):
    category = classify_issue(ticket)
    action = decide_action(category, ticket)
    response = generate_response(category, action)

    return {
        "ticket": ticket,
        "category": category,
        "action": action,
        "response": response
    }

tickets = [
    "I want a refund",
    "My account is hacked",
    "App crashes"
]

results = []

for t in tickets:
    results.append(process_ticket(t))

for r in results:
    print(r)

save_to_csv(results)