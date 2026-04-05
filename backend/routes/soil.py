"""
Soil prediction route — analyzes soil data and recommends crops/fertilizers.
"""

from flask import Blueprint, request, jsonify
from models.tabular_model import predict_soil

soil_bp = Blueprint('soil', __name__)


@soil_bp.route('/soil-prediction', methods=['POST'])
def soil_prediction():
    """
    POST /soil-prediction
    
    Analyzes soil parameters and provides crop recommendations.
    
    JSON Body:
        - ph: Soil pH value (float, 0-14)
        - moisture: Soil moisture % (float, 0-100)
        - nitrogen: Nitrogen level mg/kg (float)
        - phosphorus: Phosphorus level mg/kg (float)
        - potassium: Potassium level mg/kg (float)
    
    Returns:
        JSON with crop recommendations, fertilizer suggestions, soil health score.
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "error": "No data provided",
                "message": "Please provide soil analysis data."
            }), 400
        
        # Extract and validate inputs
        ph = data.get('ph')
        moisture = data.get('moisture')
        nitrogen = data.get('nitrogen', 150)
        phosphorus = data.get('phosphorus', 20)
        potassium = data.get('potassium', 150)
        
        # Validation
        errors = []
        
        if ph is None:
            errors.append("pH value is required")
        elif not (0 <= float(ph) <= 14):
            errors.append("pH must be between 0 and 14")
        
        if moisture is None:
            errors.append("Moisture value is required")
        elif not (0 <= float(moisture) <= 100):
            errors.append("Moisture must be between 0 and 100")
        
        if errors:
            return jsonify({
                "success": False,
                "error": "Validation failed",
                "messages": errors
            }), 400
        
        # Run prediction
        result = predict_soil(
            float(ph),
            float(moisture),
            float(nitrogen),
            float(phosphorus),
            float(potassium)
        )
        
        return jsonify(result), 200
    
    except ValueError as e:
        return jsonify({
            "success": False,
            "error": "Invalid input values",
            "message": "Please provide valid numeric values for all soil parameters."
        }), 400
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "message": "Failed to analyze soil data."
        }), 500
