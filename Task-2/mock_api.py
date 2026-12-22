
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, jsonify
import pandas as pd
from lead_routing import route_lead, REQUIRED_FIELDS

app = Flask(__name__)

@app.route("/api/leads", methods=["POST"])
def receive_leads():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Empty input received"
        }), 400

    if isinstance(data, dict):
        data = [data]

    if not isinstance(data, list):
        return jsonify({
            "success": False,
            "message": "Input must be a JSON object or list"
        }), 400

    if not all(isinstance(record, dict) for record in data):
        return jsonify({
            "success": False,
            "message": "Each event must be a JSON object"
        }), 400

    df = pd.DataFrame(data)

    missing_fields = [
        field for field in REQUIRED_FIELDS
        if field not in df.columns
    ]

    if missing_fields:
        return jsonify({
            "success": False,
            "message": "Missing required fields",
            "missing_fields": missing_fields
        }), 400

    duplicate_events = df["event_id"].duplicated(keep=False)

    df["assigned_owner"] = [
        route_lead(row, duplicate_events.iloc[index])
        for index, (_, row) in enumerate(df.iterrows())
    ]

    df.to_csv("api-webhook-output.csv", index=False)

    return jsonify({
        "success": True,
        "message": "Lead events processed successfully",
        "received_count": len(df),
        "routed_events": df.to_dict(orient="records")
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
