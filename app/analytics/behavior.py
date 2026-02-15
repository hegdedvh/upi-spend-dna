import pandas as pd

FOOD_KEYWORDS = ["swiggy", "zomato", "food", "restaurant"]
EMI_KEYWORDS = ["emi", "loan"]

def analyze_behavior(df: pd.DataFrame) -> dict:
    df["description"] = df["description"].str.lower()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    debit_df = df[df["type"] == "DEBIT"]

    total_spend = debit_df["amount"].sum()

    food_spend = debit_df[
        debit_df["description"].str.contains("|".join(FOOD_KEYWORDS))
    ]["amount"].sum()

    emi_spend = debit_df[
        debit_df["description"].str.contains("|".join(EMI_KEYWORDS))
    ]["amount"].sum()

    weekend_spend = debit_df[
        debit_df["date"].dt.weekday >= 5
    ]["amount"].sum()

    return {
        "total_spend": float(total_spend),
        "food_ratio": round(food_spend / total_spend, 2) if total_spend else 0,
        "emi_ratio": round(emi_spend / total_spend, 2) if total_spend else 0,
        "weekend_spend_ratio": round(weekend_spend / total_spend, 2) if total_spend else 0,
        "transaction_count": int(len(debit_df))
    }
