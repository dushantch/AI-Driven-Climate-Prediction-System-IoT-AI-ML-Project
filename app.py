
from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('model.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = np.array([[data['temperature'], data['humidity'], data['pressure']]])
    prediction = model.predict(features)[0]
    return jsonify({"predicted_rainfall": float(prediction)})

if __name__ == '__main__':
    app.run(debug=True)
