"""
Minimal Flask app serving the latest RandomForest pipeline.

Endpoints:
  GET  /models   -> returns available version metadata (from model_metadata.json)
  POST /predict  -> accepts {"features": [[...30 floats...], ...]} and returns
                     predicted classes using the latest model version
"""
import os
import json

import joblib
from flask import Flask, request, jsonify

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
METADATA_PATH = os.path.join(BASE_DIR, "model_metadata.json")

app = Flask(__name__)

with open(METADATA_PATH) as f:
    METADATA = json.load(f)

LATEST_VERSION = METADATA["latest_version"]
LATEST_MODEL_PATH = os.path.join(BASE_DIR, METADATA["versions"][LATEST_VERSION]["joblib_file"])
model = joblib.load(LATEST_MODEL_PATH)


@app.route("/models", methods=["GET"])
def get_models():
    return jsonify(METADATA)


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True)
    if not payload or "features" not in payload:
        return jsonify({"error": "Request body must be JSON with a 'features' key: "
                                  "a list of feature vectors (each length 30)."}), 400

    features = payload["features"]
    try:
        preds = model.predict(features)
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {e}"}), 400

    return jsonify({
        "model_version": LATEST_VERSION,
        "predictions": preds.tolist(),
    })


if __name__ == "__main__":
    app.run(port=5000)
