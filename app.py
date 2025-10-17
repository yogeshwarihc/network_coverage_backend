# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from db_utils import init_db, get_session, haversine_m
from models import Sample
import datetime

app = Flask(__name__)
CORS(app)

init_db("sqlite:///coverage.db")

@app.route("/health")
def health():
    return jsonify({"status": "up", "time": datetime.datetime.utcnow().isoformat()})

@app.route("/upload", methods=["POST"])
def upload():
    data = request.get_json()
    if not data:
        return jsonify({"error": "no data"}), 400
    items = data if isinstance(data, list) else [data]
    session = get_session()
    inserted = 0
    for it in items:
        if "latitude" in it and "longitude" in it and "signal_strength" in it:
            s = Sample(
                latitude=float(it["latitude"]),
                longitude=float(it["longitude"]),
                operator=it.get("operator"),
                network_type=it.get("network_type"),
                signal_strength=int(it["signal_strength"]),
                timestamp=it.get("timestamp", datetime.datetime.utcnow().isoformat())
            )
            session.add(s)
            inserted += 1
    session.commit()
    session.close()
    return jsonify({"status": "ok", "inserted": inserted}), 201

@app.route("/samples", methods=["GET"])
def samples():
    limit = int(request.args.get("limit", 100))
    session = get_session()
    rows = session.query(Sample).order_by(Sample.id.desc()).limit(limit).all()
    session.close()
    return jsonify([
        {
            "latitude": r.latitude,
            "longitude": r.longitude,
            "operator": r.operator,
            "network_type": r.network_type,
            "signal_strength": r.signal_strength,
            "timestamp": r.timestamp
        } for r in rows
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    
