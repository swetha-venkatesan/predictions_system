from flask import Flask, request, render_template
import pickle
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "lung.pickle")

app = Flask(__name__)
 
FEATURES = [
    "GENDER", "AGE", "SMOKING", "YELLOW_FINGERS", "ANXIETY",
    "PEER_PRESSURE", "CHRONIC_DISEASE", "FATIGUE", "ALLERGY",
    "WHEEZING", "ALCOHOL_CONSUMING", "COUGHING",
    "SHORTNESS_OF_BREATH", "SWALLOWING_DIFFICULTY", "CHEST_PAIN"
]

model = None

try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    print(f"[INFO] Model loaded successfully from {MODEL_PATH}")
    if hasattr(model, "n_features_in_"):
        print(f"[INFO] Model expects {model.n_features_in_} features")
except Exception as e:
    print(f"[ERROR] Failed to load model: {e}")


@app.route("/")
def home():
    return render_template("index.html",features=FEATURES)

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return "<h2 style='color:red;'>⚠ Model not loaded. Check server logs.</h2>", 500

    try:
        # Collect form data in the same order as FEATURES
        input_data = []
        for feature in FEATURES:
            value = request.form.get(feature, 0)
            try:
                input_data.append(float(value))
            except ValueError:
                input_data.append(0.0)

        arr = np.array([input_data], dtype=float)

        # Debugging: print what we are sending to the model
        print("[DEBUG] Features received:", request.form.to_dict())
        print("[DEBUG] Input array shape:", arr.shape)
        if hasattr(model, "n_features_in_"):
            print("[DEBUG] Model expects:", model.n_features_in_)

        # Prediction
        prediction = int(model.predict(arr)[0])
        proba = None
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(arr)[0].tolist()

        return render_template(
            "result.html",
            prediction=prediction,
            features=FEATURES,
            values=input_data,
            proba=proba
        )

    except ValueError as e:
        return f"<h2 style='color:red; text-align:center;'>⚠ Invalid input: {str(e)}</h2>", 400

   
if __name__ == "__main__":
    app.run(debug=True)
