"""
Image prediction route — handles crop image upload and disease detection.
"""

from flask import Blueprint, request, jsonify
from models.disease_model import analyze_image

predict_bp = Blueprint('predict', __name__)


@predict_bp.route('/predict-image', methods=['POST'])
def predict_image():
    """
    POST /predict-image
    
    Accepts a crop leaf image and returns disease prediction results.
    
    Form Data:
        - image: Image file (JPEG, PNG)
    
    Returns:
        JSON with disease name, confidence, treatments, etc.
    """
    try:
        if 'image' not in request.files:
            return jsonify({
                "success": False,
                "error": "No image file provided",
                "message": "Please upload a crop leaf image using the 'image' field."
            }), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({
                "success": False,
                "error": "Empty filename",
                "message": "Please select a valid image file."
            }), 400
        
        # Validate file type
        allowed_extensions = {'png', 'jpg', 'jpeg', 'webp', 'bmp'}
        file_ext = file.filename.rsplit('.', 1)[-1].lower() if '.' in file.filename else ''
        
        if file_ext not in allowed_extensions:
            return jsonify({
                "success": False,
                "error": "Invalid file type",
                "message": f"Allowed formats: {', '.join(allowed_extensions)}"
            }), 400
        
        # Read image bytes and analyze
        image_bytes = file.read()
        
        if len(image_bytes) > 10 * 1024 * 1024:  # 10MB limit
            return jsonify({
                "success": False,
                "error": "File too large",
                "message": "Maximum file size is 10MB."
            }), 400
        
        result = analyze_image(image_bytes)
        
        return jsonify(result), 200 if result["success"] else 500
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "message": "An unexpected error occurred during image analysis."
        }), 500
