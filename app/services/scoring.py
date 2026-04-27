from app.config import CONFIG

def score_lead(message: str, email: str):
    cfg = CONFIG["lead_scoring"]
    score = 0

    for word in cfg["keywords"]:
        if word in message.lower():
            score += cfg["keyword_weight"]

    if "gmail" not in email:
        score += cfg["email_weight"]

    if score >= cfg["hot_threshold"]:
        return "Hot"
    elif score >= cfg["warm_threshold"]:
        return "Warm"
    return "Cold"