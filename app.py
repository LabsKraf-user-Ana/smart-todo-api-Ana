from datetime import datetime
import joblib
from flask import Flask, jsonify, render_template, request


MODEL_PATH = "model/priority_model.pkl"

app = Flask(__name__)

# Load trained model once when the app starts
model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Missing JSON body"}), 400

        task = data.get("task")

        if not task:
            return jsonify({"error": "Missing field: task"}), 400

        prediction = model.predict([task])[0]
        probabilities = model.predict_proba([task])[0]

        class_labels = model.classes_
        confidence = max(probabilities)

        response = {
            "priority": prediction,
            "confidence": round(float(confidence), 2)
        }

        print(
            f"[{datetime.now()}] Task: '{task}' | "
            f"Priority: {prediction} | Confidence: {confidence:.2f}"
        )

        return jsonify(response), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)