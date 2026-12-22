
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def receive_webhook():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Empty webhook input"
        }), 400

    try:
        response = requests.post(
            "http://127.0.0.1:5000/api/leads",
            json=data
        )

        return jsonify(response.json()), response.status_code

    except requests.exceptions.RequestException as error:
        return jsonify({
            "success": False,
            "message": str(error)
        }), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
