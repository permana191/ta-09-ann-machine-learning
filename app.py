from flask import Flask, render_template, request, jsonify
import json
import os
import numpy as np

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "model_weights.json"), "r") as f:
    MODEL = json.load(f)

with open(os.path.join(BASE_DIR, "metrics.json"), "r") as f:
    METRICS = json.load(f)

def relu(x):
    return np.maximum(0.0, x)

def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -500, 500)))

def ann_predict(features_list):
    x = np.array(features_list, dtype=np.float64)
    mean = np.array(MODEL["scaler_mean"], dtype=np.float64)
    scale = np.array(MODEL["scaler_scale"], dtype=np.float64)
    a = (x - mean) / scale

    coefs = MODEL["coefs"]
    intercepts = MODEL["intercepts"]
    for i in range(len(coefs)):
        w = np.array(coefs[i], dtype=np.float64)
        b = np.array(intercepts[i], dtype=np.float64)
        z = np.dot(a, w) + b
        if i < len(coefs) - 1:
            a = relu(z)
        else:
            a = sigmoid(z)
    prob = float(a[0]) if a.ndim > 0 else float(a)
    return prob

@app.route("/")
def index():
    return render_template("index.html", metrics=METRICS, arch=MODEL["architecture"])

@app.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)
    hour = float(data.get("hour", 12))
    hour_sin = float(np.sin(2 * np.pi * hour / 24.0))
    hour_cos = float(np.cos(2 * np.pi * hour / 24.0))

    features = [
        float(data.get("Temperature_C", 22.0)),
        float(data.get("Humidity_pct", 50.0)),
        float(data.get("TVOC_ppb", 300.0)),
        float(data.get("eCO2_ppm", 430.0)),
        float(data.get("Raw_H2", 13050.0)),
        float(data.get("Raw_Ethanol", 20000.0)),
        float(data.get("Pressure_hPa", 939.0)),
        float(data.get("PM1_0", 1.2)),
        float(data.get("PM2_5", 1.5)),
        hour_sin,
        hour_cos
    ]
    prob = ann_predict(features)
    pred_class = 1 if prob >= 0.5 else 0
    return jsonify({
        "prediction": pred_class,
        "label": "BAHAYA ASAP / API TERDETEKSI" if pred_class == 1 else "AMAN / NORMAL",
        "probability": round(prob * 100, 2),
        "confidence": round((prob if pred_class == 1 else 1 - prob) * 100, 2),
        "cyclic_time": {"hour_sin": round(hour_sin, 4), "hour_cos": round(hour_cos, 4)}
    })

@app.route("/api/metrics")
def get_metrics():
    return jsonify(METRICS)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
