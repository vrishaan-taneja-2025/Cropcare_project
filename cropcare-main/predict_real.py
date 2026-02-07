#!/usr/bin/env python3
"""
Plant Disease Prediction Service
Loads the trained Keras model and predicts disease from uploaded images
"""

import sys
import json
import numpy as np
import tensorflow as tf
from PIL import Image
import os

# Suppress TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# Use tf_keras for Keras 2.x model compatibility
import tf_keras as keras

# Disease class labels
CLASS_NAMES = [
    'Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Blueberry___healthy',
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_',
    'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

def load_model(model_path='trained_model.keras'):
    """Load the trained Keras model"""
    try:
        # Load model using tf_keras (Keras 2.x compatible)
        model = keras.models.load_model(model_path)
        return model
    except Exception as e:
        print(json.dumps({
            'error': f'Failed to load model: {str(e)}'
        }))
        sys.exit(1)

def preprocess_image(image_path, target_size=(224, 224)):
    """
    Preprocess the image for model prediction
    Args:
        image_path: Path to the image file
        target_size: Target size for the image (default: 224x224)
    Returns:
        Preprocessed image array
    """
    try:
        # Load image
        img = Image.open(image_path)

        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')

        # Resize image
        img = img.resize(target_size)

        # Convert to array and normalize
        img_array = np.array(img)
        img_array = img_array.astype('float32') / 255.0

        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)

        return img_array
    except Exception as e:
        print(json.dumps({
            'error': f'Failed to preprocess image: {str(e)}'
        }))
        sys.exit(1)

def predict_disease(model, image_path):
    """
    Predict disease from image
    Args:
        model: Loaded Keras model
        image_path: Path to the image file
    Returns:
        Dictionary with prediction results
    """
    try:
        # Preprocess image
        img_array = preprocess_image(image_path)

        # Make prediction
        predictions = model.predict(img_array, verbose=0)

        # Get predicted class using argmax
        predicted_class_idx = np.argmax(predictions[0])
        predicted_class = CLASS_NAMES[predicted_class_idx]
        confidence = float(predictions[0][predicted_class_idx])

        # Get top 5 predictions
        top_5_idx = np.argsort(predictions[0])[-5:][::-1]
        top_5_predictions = [
            {
                'class': CLASS_NAMES[idx],
                'confidence': float(predictions[0][idx])
            }
            for idx in top_5_idx
        ]

        # Parse the predicted class name
        parts = predicted_class.split('___')
        crop = parts[0].replace('_', ' ')
        disease = parts[1].replace('_', ' ') if len(parts) > 1 else 'Unknown'

        return {
            'success': True,
            'prediction': {
                'crop': crop,
                'disease': disease,
                'full_class': predicted_class,
                'confidence': confidence,
                'confidence_percentage': f'{confidence * 100:.2f}%'
            },
            'top_predictions': top_5_predictions
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Prediction failed: {str(e)}'
        }

def main():
    """Main function to run prediction"""
    if len(sys.argv) < 2:
        print(json.dumps({
            'error': 'No image path provided'
        }))
        sys.exit(1)

    image_path = sys.argv[1]

    # Check if image exists
    if not os.path.exists(image_path):
        print(json.dumps({
            'error': f'Image file not found: {image_path}'
        }))
        sys.exit(1)

    # Load model
    model = load_model()

    # Make prediction
    result = predict_disease(model, image_path)

    # Output result as JSON
    print(json.dumps(result))

if __name__ == '__main__':
    main()
