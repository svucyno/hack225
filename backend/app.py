from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "online", "message": "AgroVision AI Backend is running"})

@app.route('/predict', methods=['POST'])
def predict():
    """Main endpoint for crop disease prediction using images"""
    # In a real app, this is where the AI model would process 'request.files['file']'
    return jsonify({
        "crop": "Tomato",
        "disease": "Early Blight",
        "confidence": 96,
        "medicine": ["Mancozeb", "Chlorothalonil"],
        "solution": "Remove infected leaves and apply fungicide weekly"
    })

@app.route('/weather-analysis', methods=['POST'])
def weather_analysis():
    return jsonify({
        "success": True,
        "temperature": 29,
        "humidity": 68,
        "rainfall": 12,
        "risk": "Medium",
        "advice": "Elevated fungal propagation risk detected at current humidity levels."
    })

@app.route('/soil-prediction', methods=['POST'])
def soil_prediction():
    return jsonify({
        "success": True,
        "ph": 6.5,
        "moisture": 45,
        "nutrients": 72,
        "crop": "Rice",
        "recommendation": "Maintain pH 6.5. Monitor moisture hourly. Increase NPK dosage."
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000, host='0.0.0.0')
