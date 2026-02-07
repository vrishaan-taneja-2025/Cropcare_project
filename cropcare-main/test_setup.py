#!/usr/bin/env python3
"""
Quick test to verify the prediction service is working
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    
    try:
        import tensorflow as tf
        print(f"✅ TensorFlow {tf.__version__}")
    except ImportError as e:
        print(f"❌ TensorFlow import failed: {e}")
        return False
    
    try:
        from PIL import Image
        print(f"✅ Pillow (PIL)")
    except ImportError as e:
        print(f"❌ Pillow import failed: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✅ NumPy {np.__version__}")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    return True

def test_model():
    """Test if model can be loaded"""
    print("\nTesting model loading...")
    
    try:
        from tensorflow import keras
        model_path = 'trained_model.keras'
        
        if not os.path.exists(model_path):
            print(f"❌ Model file not found: {model_path}")
            return False
        
        print(f"✅ Model file exists ({os.path.getsize(model_path) / 1024 / 1024:.1f} MB)")
        
        # Try to load the model (without compiling to avoid compatibility issues)
        os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # Suppress warnings
        model = keras.models.load_model(model_path, compile=False)
        print(f"✅ Model loaded successfully")
        print(f"   Input shape: {model.input_shape}")
        print(f"   Output shape: {model.output_shape}")
        
        return True
    except Exception as e:
        print(f"❌ Model loading failed: {e}")
        return False

def main():
    print("=" * 50)
    print("CropCare Prediction Service Test")
    print("=" * 50)
    print()
    
    # Test imports
    if not test_imports():
        print("\n❌ Import test failed!")
        sys.exit(1)
    
    # Test model
    if not test_model():
        print("\n❌ Model test failed!")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("✅ All tests passed!")
    print("=" * 50)
    print("\nThe prediction service is ready to use.")
    print("Start the server with: npm start")

if __name__ == '__main__':
    main()
