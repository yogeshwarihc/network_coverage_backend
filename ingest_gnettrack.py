# ingest_gnettrack.py
import pandas as pd
import requests
import os

BACKEND_URL = "http://127.0.0.1:5000/upload"

def upload_csv(path):
    df = pd.read_csv(path, sep=None, engine="python")
    # Try to map columns
    df = df.rename(columns={
        "Longitude": "longitude",
        "Latitude": "latitude",
        "Operatorname": "operator",
        "NetworkTech": "network_type",
        "Level": "signal_strength",
        "Timestamp": "timestamp"
    })
    df = df.dropna(subset=["latitude", "longitude", "signal_strength"])
    # Replace invalid 1111
    df = df[df["signal_strength"] != 1111]

    batch, results = [], []
    for _, row in df.iterrows():
        batch.append({
            "latitude": float(row["latitude"]),
            "longitude": float(row["longitude"]),
            "operator": str(row.get("operator", "")),
            "network_type": str(row.get("network_type", "")),
            "signal_strength": int(row["signal_strength"]),
            "timestamp": str(row.get("timestamp", ""))
        })
        if len(batch) >= 200:
            r = requests.post(BACKEND_URL, json=batch)
            results.append(r.json())
            batch = []
    if batch:
        r = requests.post(BACKEND_URL, json=batch)
        results.append(r.json())
    print("Upload done:", results)

if __name__ == "__main__":
    folder = "dataset"
    for f in os.listdir(folder):
        if f.endswith(".csv"):
            upload_csv(os.path.join(folder, f))
