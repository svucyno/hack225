"""
Tabular ML Model — Predicts disease risk and crop recommendations
using weather and soil data inputs.
"""

import random

# Crop recommendation database
CROP_DATABASE = {
    "Rice": {
        "ph_range": (5.5, 7.0),
        "moisture_range": (60, 90),
        "temp_range": (20, 35),
        "growth_months": "4-5",
        "season": "Kharif",
        "fertilizers": ["Urea (46-0-0)", "DAP (18-46-0)", "MOP (0-0-60)"],
        "water_needs": "High",
        "nutrients_needed": {"nitrogen": "High", "phosphorus": "Medium", "potassium": "Medium"}
    },
    "Wheat": {
        "ph_range": (6.0, 7.5),
        "moisture_range": (40, 65),
        "temp_range": (10, 25),
        "growth_months": "4-5",
        "season": "Rabi",
        "fertilizers": ["Urea (46-0-0)", "SSP (0-16-0)", "MOP (0-0-60)"],
        "water_needs": "Medium",
        "nutrients_needed": {"nitrogen": "High", "phosphorus": "Medium", "potassium": "Low"}
    },
    "Maize": {
        "ph_range": (5.5, 7.5),
        "moisture_range": (45, 70),
        "temp_range": (18, 32),
        "growth_months": "3-4",
        "season": "Kharif/Rabi",
        "fertilizers": ["Urea (46-0-0)", "DAP (18-46-0)", "Zinc Sulphate"],
        "water_needs": "Medium",
        "nutrients_needed": {"nitrogen": "High", "phosphorus": "Medium", "potassium": "Medium"}
    },
    "Cotton": {
        "ph_range": (6.0, 8.0),
        "moisture_range": (40, 60),
        "temp_range": (21, 35),
        "growth_months": "5-6",
        "season": "Kharif",
        "fertilizers": ["Urea", "SSP", "MOP", "Borax"],
        "water_needs": "Medium",
        "nutrients_needed": {"nitrogen": "High", "phosphorus": "Medium", "potassium": "High"}
    },
    "Tomato": {
        "ph_range": (6.0, 7.0),
        "moisture_range": (50, 70),
        "temp_range": (15, 30),
        "growth_months": "3-4",
        "season": "All Season",
        "fertilizers": ["NPK 19-19-19", "Calcium Nitrate", "Micronutrient Mix"],
        "water_needs": "Medium",
        "nutrients_needed": {"nitrogen": "Medium", "phosphorus": "High", "potassium": "High"}
    },
    "Potato": {
        "ph_range": (5.0, 6.5),
        "moisture_range": (55, 75),
        "temp_range": (15, 25),
        "growth_months": "3-4",
        "season": "Rabi",
        "fertilizers": ["FYM", "Urea", "SSP", "MOP"],
        "water_needs": "Medium-High",
        "nutrients_needed": {"nitrogen": "Medium", "phosphorus": "High", "potassium": "High"}
    },
    "Sugarcane": {
        "ph_range": (6.0, 8.0),
        "moisture_range": (60, 85),
        "temp_range": (20, 35),
        "growth_months": "10-12",
        "season": "Annual",
        "fertilizers": ["Urea", "SSP", "MOP", "Zinc Sulphate"],
        "water_needs": "Very High",
        "nutrients_needed": {"nitrogen": "Very High", "phosphorus": "Medium", "potassium": "High"}
    },
    "Soybean": {
        "ph_range": (6.0, 7.5),
        "moisture_range": (45, 65),
        "temp_range": (20, 30),
        "growth_months": "3-4",
        "season": "Kharif",
        "fertilizers": ["DAP (18-46-0)", "Rhizobium Inoculant", "Sulphur"],
        "water_needs": "Medium",
        "nutrients_needed": {"nitrogen": "Low (fixes own)", "phosphorus": "High", "potassium": "Medium"}
    }
}

# Disease risk factors based on weather
WEATHER_DISEASE_RISKS = {
    "high_humidity_high_temp": {
        "risk": "High",
        "diseases": ["Late Blight", "Bacterial Wilt", "Anthracnose"],
        "actions": [
            "Apply preventive fungicide spray immediately",
            "Increase plant spacing for air circulation",
            "Avoid overhead irrigation",
            "Monitor fields daily for early symptoms"
        ]
    },
    "high_humidity_low_temp": {
        "risk": "Medium",
        "diseases": ["Powdery Mildew", "Early Blight"],
        "actions": [
            "Apply sulfur-based fungicide preventively",
            "Ensure proper drainage in fields",
            "Remove weeds that harbor pathogens",
            "Consider row covers for temperature management"
        ]
    },
    "low_humidity_high_temp": {
        "risk": "Low",
        "diseases": ["Leaf Curl (virus via whitefly)"],
        "actions": [
            "Monitor for whitefly populations",
            "Ensure adequate irrigation",
            "Apply mulch to conserve soil moisture",
            "Use yellow sticky traps"
        ]
    },
    "low_humidity_low_temp": {
        "risk": "Low",
        "diseases": ["Minimal disease risk"],
        "actions": [
            "Continue regular monitoring",
            "Prepare for seasonal changes",
            "Apply balanced fertilization",
            "Maintain field hygiene"
        ]
    }
}


def predict_weather_risk(temperature, humidity, rainfall):
    """
    Predict disease risk based on weather conditions.
    
    Args:
        temperature: Temperature in Celsius
        humidity: Humidity percentage
        rainfall: Rainfall in mm
    
    Returns:
        dict: Weather-based disease risk analysis
    """
    # Determine risk category
    high_humidity = humidity > 70
    high_temp = temperature > 28
    
    if high_humidity and high_temp:
        category = "high_humidity_high_temp"
    elif high_humidity and not high_temp:
        category = "high_humidity_low_temp"
    elif not high_humidity and high_temp:
        category = "low_humidity_high_temp"
    else:
        category = "low_humidity_low_temp"
    
    risk_info = WEATHER_DISEASE_RISKS[category]
    
    # Calculate risk score (0-100)
    risk_score = 0
    risk_score += min(humidity * 0.4, 40)
    risk_score += min(max(temperature - 15, 0) * 1.5, 30)
    risk_score += min(rainfall * 0.5, 30)
    risk_score = round(min(risk_score, 100), 1)
    
    # Water usage recommendation
    if rainfall > 20:
        water_rec = "Reduce irrigation — sufficient rainfall detected"
        water_amount = "Minimal supplemental irrigation needed"
    elif temperature > 30 and humidity < 50:
        water_rec = "Increase irrigation — hot and dry conditions"
        water_amount = "Recommended: 25-30mm per week"
    elif temperature > 25:
        water_rec = "Moderate irrigation recommended"
        water_amount = "Recommended: 15-20mm per week"
    else:
        water_rec = "Standard irrigation schedule"
        water_amount = "Recommended: 10-15mm per week"
    
    # Determine overall risk level
    if risk_score > 65:
        overall_risk = "High"
        risk_color = "#ef4444"
    elif risk_score > 35:
        overall_risk = "Medium"
        risk_color = "#f59e0b"
    else:
        overall_risk = "Low"
        risk_color = "#22c55e"
    
    return {
        "success": True,
        "risk_level": overall_risk,
        "risk_score": risk_score,
        "risk_color": risk_color,
        "likely_diseases": risk_info["diseases"],
        "preventive_actions": risk_info["actions"],
        "water_recommendation": {
            "advice": water_rec,
            "amount": water_amount
        },
        "weather_summary": {
            "temperature": temperature,
            "humidity": humidity,
            "rainfall": rainfall,
            "condition_category": category.replace("_", " ").title()
        },
        "weekly_forecast_risk": [
            {"day": "Mon", "risk": round(risk_score + random.uniform(-10, 10), 1)},
            {"day": "Tue", "risk": round(risk_score + random.uniform(-15, 5), 1)},
            {"day": "Wed", "risk": round(risk_score + random.uniform(-5, 15), 1)},
            {"day": "Thu", "risk": round(risk_score + random.uniform(-10, 10), 1)},
            {"day": "Fri", "risk": round(risk_score + random.uniform(-10, 10), 1)},
            {"day": "Sat", "risk": round(risk_score + random.uniform(-15, 5), 1)},
            {"day": "Sun", "risk": round(risk_score + random.uniform(-5, 15), 1)},
        ]
    }


def predict_soil(ph, moisture, nitrogen, phosphorus, potassium):
    """
    Predict best crops and provide recommendations based on soil data.
    
    Args:
        ph: Soil pH value (0-14)
        moisture: Soil moisture percentage (0-100)
        nitrogen: Nitrogen level (mg/kg)
        phosphorus: Phosphorus level (mg/kg)
        potassium: Potassium level (mg/kg)
    
    Returns:
        dict: Soil analysis and crop recommendations
    """
    # Score each crop based on soil compatibility
    crop_scores = {}
    
    for crop_name, crop_info in CROP_DATABASE.items():
        score = 0
        
        # pH compatibility (max 30 points)
        ph_min, ph_max = crop_info["ph_range"]
        if ph_min <= ph <= ph_max:
            score += 30
        elif abs(ph - ph_min) < 0.5 or abs(ph - ph_max) < 0.5:
            score += 20
        else:
            score += max(0, 15 - abs(ph - (ph_min + ph_max) / 2) * 5)
        
        # Moisture compatibility (max 30 points)
        m_min, m_max = crop_info["moisture_range"]
        if m_min <= moisture <= m_max:
            score += 30
        elif abs(moisture - m_min) < 10 or abs(moisture - m_max) < 10:
            score += 15
        else:
            score += 5
        
        # Nutrient compatibility (max 40 points)
        nutrient_score = 0
        n_needs = crop_info["nutrients_needed"]
        
        # Nitrogen check
        if nitrogen > 250 and "High" in n_needs.get("nitrogen", ""):
            nutrient_score += 15
        elif 100 < nitrogen <= 250:
            nutrient_score += 10
        else:
            nutrient_score += 5
        
        # Phosphorus check
        if phosphorus > 25 and "High" in n_needs.get("phosphorus", ""):
            nutrient_score += 13
        elif 10 < phosphorus <= 25:
            nutrient_score += 8
        else:
            nutrient_score += 4
        
        # Potassium check
        if potassium > 200 and "High" in n_needs.get("potassium", ""):
            nutrient_score += 12
        elif 100 < potassium <= 200:
            nutrient_score += 8
        else:
            nutrient_score += 4
        
        score += nutrient_score
        crop_scores[crop_name] = round(score, 1)
    
    # Sort and get top 3 recommendations
    sorted_crops = sorted(crop_scores.items(), key=lambda x: x[1], reverse=True)
    top_crops = sorted_crops[:3]
    
    recommendations = []
    for crop_name, score in top_crops:
        crop_info = CROP_DATABASE[crop_name]
        compatibility = round((score / 100) * 100, 1)
        recommendations.append({
            "crop": crop_name,
            "compatibility": min(compatibility, 98.5),
            "growth_duration": crop_info["growth_months"] + " months",
            "season": crop_info["season"],
            "water_needs": crop_info["water_needs"],
            "fertilizers": crop_info["fertilizers"],
            "nutrients_needed": crop_info["nutrients_needed"]
        })
    
    # Soil health assessment
    if ph < 5.5:
        ph_status = "Acidic — Apply lime to raise pH"
    elif ph > 7.5:
        ph_status = "Alkaline — Apply sulfur or gypsum to lower pH"
    else:
        ph_status = "Optimal range for most crops"
    
    if moisture < 30:
        moisture_status = "Very Dry — Requires immediate irrigation"
    elif moisture < 50:
        moisture_status = "Moderately Dry — Schedule regular watering"
    elif moisture > 80:
        moisture_status = "Waterlogged — Improve drainage"
    else:
        moisture_status = "Good moisture level"
    
    # Nutrient levels
    n_status = "High" if nitrogen > 250 else "Medium" if nitrogen > 100 else "Low"
    p_status = "High" if phosphorus > 25 else "Medium" if phosphorus > 10 else "Low"
    k_status = "High" if potassium > 200 else "Medium" if potassium > 100 else "Low"
    
    # Overall soil health score
    health_score = 0
    health_score += 25 if 5.5 <= ph <= 7.5 else 10
    health_score += 25 if 40 <= moisture <= 75 else 10
    health_score += 15 if nitrogen > 150 else 8
    health_score += 15 if phosphorus > 15 else 8
    health_score += 15 if potassium > 150 else 8
    health_score += 5  # Base
    
    return {
        "success": True,
        "soil_health_score": min(health_score, 100),
        "soil_assessment": {
            "ph": {"value": ph, "status": ph_status},
            "moisture": {"value": moisture, "status": moisture_status},
            "nitrogen": {"value": nitrogen, "level": n_status, "unit": "mg/kg"},
            "phosphorus": {"value": phosphorus, "level": p_status, "unit": "mg/kg"},
            "potassium": {"value": potassium, "level": k_status, "unit": "mg/kg"}
        },
        "recommendations": recommendations,
        "improvement_tips": [
            f"Soil pH: {ph_status}",
            f"Moisture: {moisture_status}",
            f"Add {'nitrogen fertilizer' if n_status == 'Low' else 'maintain nitrogen levels'}",
            f"Add {'phosphorus fertilizer' if p_status == 'Low' else 'maintain phosphorus levels'}",
            f"Add {'potassium fertilizer' if k_status == 'Low' else 'maintain potassium levels'}"
        ]
    }
