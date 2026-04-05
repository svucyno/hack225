"""
Disease Detection Model — Simulates CNN-based crop disease classification.
In production, replace with a trained TensorFlow/Keras model.
"""

import random
import numpy as np
from PIL import Image
import io

# Disease database with treatments
DISEASE_DATABASE = {
    "Early Blight": {
        "pathogen": "Alternaria solani",
        "description": "Fungal disease causing concentric ring-shaped brown lesions on leaves",
        "confidence_range": (0.85, 0.98),
        "severity": "Medium",
        "treatments": [
            "Apply Mancozeb 75% WP @ 2.5g/L of water",
            "Spray Chlorothalonil at 2g/L at 10-day intervals",
            "Remove and destroy infected plant debris",
            "Ensure proper spacing for air circulation"
        ],
        "prevention": [
            "Use disease-resistant varieties",
            "Practice crop rotation (3-year cycle)",
            "Avoid overhead irrigation",
            "Apply mulch to prevent soil splash"
        ]
    },
    "Late Blight": {
        "pathogen": "Phytophthora infestans",
        "description": "Devastating oomycete disease causing water-soaked lesions that turn brown-black",
        "confidence_range": (0.82, 0.97),
        "severity": "High",
        "treatments": [
            "Apply Metalaxyl + Mancozeb (Ridomil Gold) @ 2.5g/L",
            "Spray Cymoxanil + Mancozeb at first sign of disease",
            "Remove and destroy all infected plants immediately",
            "Apply copper-based fungicides preventively"
        ],
        "prevention": [
            "Plant certified disease-free seed tubers",
            "Avoid planting in low-lying, poorly drained areas",
            "Monitor weather conditions for blight-favorable periods",
            "Destroy volunteer plants and cull piles"
        ]
    },
    "Powdery Mildew": {
        "pathogen": "Erysiphe cichoracearum",
        "description": "White powdery fungal growth on leaf surfaces reducing photosynthesis",
        "confidence_range": (0.88, 0.99),
        "severity": "Low",
        "treatments": [
            "Apply Sulfur dust @ 25-30 kg/ha",
            "Spray Karathane (Dinocap) @ 1ml/L of water",
            "Use Trichoderma viride as biocontrol agent",
            "Apply neem oil spray (2%) weekly"
        ],
        "prevention": [
            "Ensure adequate sunlight exposure",
            "Avoid excessive nitrogen fertilization",
            "Maintain proper plant spacing",
            "Water at the base of plants, not overhead"
        ]
    },
    "Leaf Curl": {
        "pathogen": "Tomato leaf curl virus (ToLCV)",
        "description": "Viral disease causing upward curling, puckering, and yellowing of leaves",
        "confidence_range": (0.80, 0.95),
        "severity": "High",
        "treatments": [
            "Remove and destroy infected plants immediately",
            "Control whitefly vectors with Imidacloprid @ 0.3ml/L",
            "Apply yellow sticky traps for whitefly monitoring",
            "Use reflective mulches to repel whiteflies"
        ],
        "prevention": [
            "Use virus-resistant varieties",
            "Install insect-proof netting in nurseries",
            "Maintain weed-free fields",
            "Avoid planting near infected fields"
        ]
    },
    "Bacterial Wilt": {
        "pathogen": "Ralstonia solanacearum",
        "description": "Soil-borne bacterial disease causing rapid wilting without yellowing",
        "confidence_range": (0.78, 0.93),
        "severity": "High",
        "treatments": [
            "No effective chemical treatment available",
            "Remove and destroy infected plants with surrounding soil",
            "Solarize soil for 4-6 weeks before planting",
            "Apply Trichoderma harzianum to soil"
        ],
        "prevention": [
            "Practice long crop rotation (4+ years)",
            "Use resistant rootstocks for grafting",
            "Improve soil drainage",
            "Avoid damage to roots during cultivation"
        ]
    },
    "Healthy": {
        "pathogen": "None",
        "description": "The plant appears healthy with no visible signs of disease",
        "confidence_range": (0.90, 0.99),
        "severity": "None",
        "treatments": [
            "No treatment needed — continue current care practices",
            "Maintain regular watering schedule",
            "Apply balanced fertilizer as needed"
        ],
        "prevention": [
            "Continue monitoring regularly",
            "Maintain crop rotation practices",
            "Keep field clean and weed-free",
            "Scout for early signs of pest or disease"
        ]
    },
    "Anthracnose": {
        "pathogen": "Colletotrichum species",
        "description": "Fungal disease causing dark, sunken lesions on fruits, leaves, and stems",
        "confidence_range": (0.83, 0.96),
        "severity": "Medium",
        "treatments": [
            "Spray Carbendazim 50% WP @ 1g/L of water",
            "Apply Copper oxychloride @ 3g/L of water",
            "Remove infected fruits and plant parts",
            "Use hot water treatment for seeds (52°C for 30 min)"
        ],
        "prevention": [
            "Use disease-free seeds and transplants",
            "Avoid working with wet plants",
            "Ensure proper drainage",
            "Apply preventive fungicide sprays"
        ]
    },
    "Mosaic Virus": {
        "pathogen": "Tobacco mosaic virus (TMV)",
        "description": "Viral disease causing mottled light and dark green patterns on leaves",
        "confidence_range": (0.79, 0.94),
        "severity": "Medium",
        "treatments": [
            "No cure available — remove infected plants",
            "Control aphid vectors with insecticides",
            "Disinfect tools with 10% bleach solution",
            "Spray milk solution (1:9) as preventive measure"
        ],
        "prevention": [
            "Use virus-free seed and transplants",
            "Wash hands with soap before handling plants",
            "Control weed hosts around the field",
            "Avoid tobacco use near plants"
        ]
    }
}


def analyze_image(image_bytes):
    """
    Analyze a crop image for disease detection.
    
    In production, this would load a trained CNN model and run inference.
    Currently uses intelligent simulation based on image properties.
    
    Args:
        image_bytes: Raw image bytes
    
    Returns:
        dict: Prediction results
    """
    try:
        # Open and analyze the image
        img = Image.open(io.BytesIO(image_bytes))
        img_array = np.array(img.resize((224, 224)))
        
        # Use image statistics to create deterministic-ish results
        mean_r = np.mean(img_array[:, :, 0]) if len(img_array.shape) == 3 else np.mean(img_array)
        mean_g = np.mean(img_array[:, :, 1]) if len(img_array.shape) == 3 else np.mean(img_array)
        mean_b = np.mean(img_array[:, :, 2]) if len(img_array.shape) == 3 else np.mean(img_array)
        
        # Color-based heuristic for demo (green = healthier)
        green_ratio = mean_g / (mean_r + mean_g + mean_b + 1e-6)
        brown_ratio = mean_r / (mean_r + mean_g + mean_b + 1e-6)
        
        diseases = list(DISEASE_DATABASE.keys())
        
        if green_ratio > 0.40:
            selected_disease = "Healthy"
        elif brown_ratio > 0.42:
            selected_disease = random.choice(["Early Blight", "Late Blight", "Anthracnose"])
        elif mean_g < 100:
            selected_disease = random.choice(["Bacterial Wilt", "Leaf Curl"])
        else:
            selected_disease = random.choice([d for d in diseases if d != "Healthy"])
        
        disease_info = DISEASE_DATABASE[selected_disease]
        confidence = round(random.uniform(*disease_info["confidence_range"]) * 100, 1)
        
        # Generate vegetation health index
        vhi = round(green_ratio * 100, 1)
        
        # Generate spot density (simulated)
        spot_density = 0 if selected_disease == "Healthy" else round(random.uniform(5, 45), 1)
        
        return {
            "success": True,
            "disease": selected_disease,
            "confidence": confidence,
            "pathogen": disease_info["pathogen"],
            "description": disease_info["description"],
            "severity": disease_info["severity"],
            "treatments": disease_info["treatments"],
            "prevention": disease_info["prevention"],
            "metrics": {
                "vegetation_health_index": vhi,
                "spot_density": spot_density,
                "leaf_area_affected": round(spot_density * 1.8, 1) if spot_density > 0 else 0,
                "chlorophyll_level": round(vhi * 0.85, 1)
            },
            "image_analysis": {
                "width": img.width,
                "height": img.height,
                "dominant_colors": {
                    "red": round(mean_r, 1),
                    "green": round(mean_g, 1),
                    "blue": round(mean_b, 1)
                }
            }
        }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Failed to analyze image. Please upload a valid crop leaf image."
        }
