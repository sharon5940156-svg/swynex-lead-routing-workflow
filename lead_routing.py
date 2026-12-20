
import pandas as pd

OWNER_RULES = {
    "Small business": "Small Business Team",
    "Mid-market": "Mid-Market Team",
    "Enterprise": "Enterprise Team"
}

VALID_STATUSES = ["open", "pending", "closed"]
REQUIRED_FIELDS = ["event_id", "lead_id", "segment", "status", "attempt"]


def route_lead(row, duplicate_event=False):
    # Check for duplicate event IDs
    if duplicate_event:
        return "Review Required"

    # Check required fields
    for field in REQUIRED_FIELDS:
        if pd.isna(row[field]) or str(row[field]).strip() == "":
            return "Review Required"

    # Validate attempt value
    try:
        attempt = float(row["attempt"])
        if attempt <= 0 or not attempt.is_integer():
            return "Review Required"
    except (ValueError, TypeError):
        return "Review Required"

    segment = row["segment"]
    status = row["status"]

    # Validate segment and status
    if segment not in OWNER_RULES:
        return "Review Required"

    if status not in VALID_STATUSES:
        return "Review Required"

    # Apply routing rules
    if status == "open":
        return OWNER_RULES[segment]

    if status == "pending":
        return "Pending Queue"

    return "Closed - No Active Assignment"


def main():
    df = pd.read_csv("practice-data.csv")

    if not all(field in df.columns for field in REQUIRED_FIELDS):
        raise ValueError("Input CSV is missing required columns.")

    duplicate_events = df["event_id"].duplicated(keep=False)

    df["assigned_owner"] = [
        route_lead(row, duplicate_events.iloc[index])
        for index, (_, row) in enumerate(df.iterrows())
    ]

    df.to_csv("routed-leads.csv", index=False)

    print("Lead routing completed.")
    print(df[["lead_id", "segment", "status", "assigned_owner"]])


if __name__ == "__main__":
    main()
