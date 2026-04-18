# 🌾 Crop Recommendation System

A farmer-friendly web application that recommends the best crop based on soil nutrients and weather conditions.

## Project Structure
- `app.py` — Flask web application and prediction logic
- `model.pkl` — Trained Random Forest model
- `model.py` — Script to train and save the model
- `templates/index.html` — User-facing form and result page
- `static/style.css` — Green-themed UI styling
- `requirements.txt` — Python dependencies
- `data/crop.csv` — Dataset used for training

## Features
- Clean agricultural UI suitable for rural users
- Input validation for all crop parameters
- Predicts crop from N, P, K, temperature, humidity, pH, and rainfall
- Displays result in a styled card with Hindi suggestions
- Responsive layout for mobile and desktop screens

## Setup
1. Create a virtual environment and activate it:

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Train the model (optional if `model.pkl` already exists):

```powershell
python model.py
```

4. Run the web app:

```powershell
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Notes
- The app is ready to upload to GitHub and run locally.
- Update `data/crop.csv` and retrain the model with `python model.py` when you want newer predictions.
