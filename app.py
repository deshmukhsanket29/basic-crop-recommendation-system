from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load the trained Random Forest model
MODEL_PATH = "model.pkl"
model = joblib.load(MODEL_PATH)

# Hindi crop suggestions for friendly output
CROP_HINTS = {
    "rice": "धान (Dhaan)",
    "wheat": "गेहूँ (Gehun)",
    "maize": "मक्का (Makka)",
    "cotton": "कपास (Kapās)",
    "millets": "ज्वार/बाजरा (Jwar/Bajra)",
    "sugarcane": "गन्ना (Ganna)",
    "lentil": "दाल (Dal)",
    "tea": "चाय (Chai)",
    "coffee": "कॉफ़ी (Coffee)",
    "barley": "जौ (Jau)",
}

FIELD_LABELS = {
    "N": "Nitrogen (N)",
    "P": "Phosphorus (P)",
    "K": "Potassium (K)",
    "temperature": "Temperature (°C)",
    "humidity": "Humidity (%)",
    "ph": "pH",
    "rainfall": "Rainfall (mm)",
}

@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    prediction = None
    hindi = None
    values = {key: "" for key in FIELD_LABELS}

    if request.method == "POST":
        values = {key: request.form.get(key, "").strip() for key in FIELD_LABELS}

        try:
            features = [float(values[field]) for field in FIELD_LABELS]
            if any(value < 0 for value in features):
                raise ValueError("Negative values are not allowed.")

            data = pd.DataFrame([features], columns=list(FIELD_LABELS.keys()))
            crop_value = model.predict(data)[0]
            prediction = crop_value.title()
            hindi = CROP_HINTS.get(crop_value.lower(), "")
        except ValueError:
            error = "कृपया सभी फ़ील्ड में मान्य संख्याएँ डालें और नकारात्मक मान न रखें।"

    return render_template(
        "index.html",
        values=values,
        prediction=prediction,
        hindi=hindi,
        error=error,
    )

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
