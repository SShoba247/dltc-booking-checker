from flask import Flask, request, jsonify, abort
from flask_cors import CORS
import os, json, time

DATA_FILE = os.environ.get("DLTC_DATA_FILE", "data/slots.json")
API_KEY = os.environ.get("DLTC_API_KEY", "changeme")

app = Flask(__name__)
CORS(app)

def load_slots():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []

@app.route("/api/slots", methods=["GET"])
def get_slots():
    city = request.args.get("city", "").lower()
    booking_type = request.args.get("type", "").lower()
    slots = load_slots()
    # basic filter by city
    if city:
        slots = [s for s in slots if city in s.get("dltc", "").lower()]
    return jsonify(slots)

@app.route("/api/update", methods=["POST"])
def update_slots():
    key = request.headers.get("X-API-KEY")
    if not key or key != API_KEY:
        abort(401)
    payload = request.get_json()
    if not isinstance(payload, list):
        return jsonify({"error":"expected list of slots"}), 400
    # basic validation
    for item in payload:
        if "dltc" not in item or "date" not in item:
            return jsonify({"error":"each item needs dltc and date"}), 400
    # write file
    os.makedirs(os.path.dirname(DATA_FILE) or ".", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(payload, f, indent=2)
    return jsonify({"status":"ok","updated": len(payload)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
