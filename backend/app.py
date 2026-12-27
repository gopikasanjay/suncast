# os builds file paths that work from any folder
import os
# joblib loads the saved model
import joblib
# pandas makes a table from the input values
import pandas as pd
# Flask runs the server; request reads input; jsonify sends JSON back
from flask import Flask, request, jsonify
# CORS lets your web page call this server
from flask_cors import CORS

# create the Flask app
app = Flask(__name__)
# allow requests from the frontend
CORS(app)

# find the folder that contains this file
here = os.path.dirname(os.path.abspath(__file__))
# load() reads the trained model from the models folder
model = joblib.load(os.path.join(here, "..", "models", "model.pkl"))

# run predict() when data is sent (POST) to /predict
@app.route("/predict", methods=["POST"])
def predict():
    # get_json() reads the values sent by JavaScript
    data = request.get_json()
    # one-row table with the same column names used in training
    row = pd.DataFrame([{
        "AC_POWER": float(data["power"]),           # current power
        "IRRADIATION": float(data["sun"]),          # sunlight
        "MODULE_TEMPERATURE": float(data["temp"]),  # panel temperature
    }])
    # predict() returns a list, so take the first value
    result = model.predict(row)[0]
    # send it back rounded to 2 decimals
    return jsonify({"prediction": round(float(result), 2)})

# start the server only when this file is run directly
if __name__ == "__main__":
    # port 5000 matches the address in script.js
    app.run(port=5000, debug=True)