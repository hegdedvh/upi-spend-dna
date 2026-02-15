import pandas as pd

COLUMN_MAP = {
    "date": ["Date", "Transaction Date", "Txn Date"],
    "description": ["Description", "Narration", "Particulars"],
    "debit": ["Debit", "Withdrawal Amt", "Dr"],
    "credit": ["Credit", "Deposit Amt", "Cr"]
}

def normalize_statement(df: pd.DataFrame) -> pd.DataFrame:
    col_map = {}

    for key, possible_cols in COLUMN_MAP.items():
        for col in possible_cols:
            if col in df.columns:
                col_map[key] = col
                break

    normalized_df = pd.DataFrame()
    normalized_df["date"] = df[col_map["date"]]
    normalized_df["description"] = df[col_map["description"]]

    # 🔥 CRITICAL FIX: force numeric conversion
    debit_series = pd.to_numeric(df[col_map["debit"]], errors="coerce").fillna(0)
    credit_series = pd.to_numeric(df[col_map["credit"]], errors="coerce").fillna(0)

    normalized_df["amount"] = debit_series
    normalized_df["type"] = "DEBIT"

    credit_mask = credit_series > 0
    normalized_df.loc[credit_mask, "amount"] = credit_series
    normalized_df.loc[credit_mask, "type"] = "CREDIT"

    return normalized_df
