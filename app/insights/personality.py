def generate_personality(metrics: dict) -> dict:
    personality = []
    risks = []

    if metrics["food_ratio"] > 0.3:
        personality.append("Lifestyle Spender")

    if metrics["emi_ratio"] > 0.4:
        risks.append("High EMI Burden")

    if metrics["weekend_spend_ratio"] > 0.4:
        personality.append("Weekend Heavy Spender")

    if not personality:
        personality.append("Balanced Spender")

    return {
        "financial_personality": personality,
        "risk_flags": risks
    }
