import re

def parse_user_input(text):

    text = text.lower()

    city = "Manali"
    budget = 10000
    days = 3
    interest = "Nature"

    if "goa" in text:
        city = "Goa"
    elif "delhi" in text:
        city = "Delhi"
    elif "manali" in text:
        city = "Manali"

    budget_match = re.search(r'\d+', text)
    if budget_match:
        budget = int(budget_match.group())

    day_match = re.search(r'(\d+)\s*day', text)
    if day_match:
        days = int(day_match.group(1))

    if "adventure" in text:
        interest = "Adventure"
    elif "shopping" in text:
        interest = "Shopping"
    elif "beach" in text:
        interest = "Relaxation"
    elif "history" in text:
        interest = "Historic"

    return city, budget, days, interest