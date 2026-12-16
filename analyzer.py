import pandas as pd


def analyze_transactions(df):
    df = df.copy()

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp").reset_index(drop=True)

    df["risk_score"] = 0
    df["risk_reason"] = ""

    for i, row in df.iterrows():
        score = 0
        reasons = []

        # Rule 1: High-value transaction
        if row["amount"] >= 100000:
            score += 40
            reasons.append("High-value transaction")

        # Rule 2: Multiple incoming payments
        recent = df[
            (df["receiver"] == row["receiver"]) &
            (df["timestamp"] <= row["timestamp"]) &
            (df["timestamp"] >= row["timestamp"] -
             pd.Timedelta(minutes=10))
        ]

        if recent["sender"].nunique() >= 3:
            score += 40
            reasons.append("Multiple senders within 10 minutes")

        # Rule 3: Rapid movement of received funds
        incoming = df[
            (df["receiver"] == row["sender"]) &
            (df["timestamp"] < row["timestamp"]) &
            (df["timestamp"] >= row["timestamp"] -
             pd.Timedelta(minutes=10))
        ]

        received = incoming["amount"].sum()

        if received > 0 and row["amount"] >= received * 0.8:
            score += 50
            reasons.append("Rapid movement of received funds")

        df.at[i, "risk_score"] = min(score, 100)
        df.at[i, "risk_reason"] = (
            ", ".join(reasons) if reasons
            else "No indicators detected"
        )

    df["risk_level"] = df["risk_score"].apply(
        lambda score: "HIGH" if score >= 70
        else "MEDIUM" if score >= 30
        else "LOW"
    )

    return df