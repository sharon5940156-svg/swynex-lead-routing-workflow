
import pandas as pd

# Team ownership rules
OWNER_RULES = {
    "Small business": "Small Business Team",
    "Mid-market": "Mid-Market Team",
    "Enterprise": "Enterprise Team"
}

VALID_STATUSES = ["open", "pending", "closed"]


def route_lead(row):
    """Determine the correct owner based on lead segment and status."""

    required_fields = ["event_id", "lead_id", "segment", "status", "attempt"]

    # Check required fields
    for field in required_fields:
        if pd.isna(row[field]) or str(row[field]).strip() == "":
            return "Review Required"

    segment = row["segment"]
    status = row["status"]

    # Validate segment and status
    if segment not in OWNER_RULES:
        return "Review Required"

    if status not in VALID_STATUSES:
        return "Review Required"

    # Route based on status
    if status == "open":
        return OWNER_RULES[segment]
    elif status == "pending":
        return "Pending Queue"
    else:
        return "Closed - No Active Assignment"


def main():
    input_file = "practice-data.csv"
    output_file = "routed-leads.csv"

    df = pd.read_csv(input_file)

    required_fields = ["event_id", "lead_id", "segment", "status", "attempt"]

    if not all(field in df.columns for field in required_fields):
        raise ValueError("Input CSV is missing required columns.")

    df["assigned_owner"] = df.apply(route_lead, axis=1)

    df.to_csv(output_file, index=False)

    print("Lead routing completed.")
    print(df[["lead_id", "segment", "status", "assigned_owner"]])


if __name__ == "__main__":
    main()
