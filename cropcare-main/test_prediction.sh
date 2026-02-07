#!/bin/bash

echo "🧪 Testing Disease Prediction API"
echo "=================================="
echo ""

# Check if server is running
if ! curl -s http://localhost:3000/api/health > /dev/null; then
    echo "❌ Server is not running!"
    echo "Please start the server with: npm start"
    exit 1
fi

echo "✅ Server is running"
echo ""

# Create a test image (simple colored square)
echo "Creating test image..."
python3 << 'PYTHON_SCRIPT'
from PIL import Image
import numpy as np

# Create a simple 128x128 green image (simulating a leaf)
img = Image.new('RGB', (128, 128), color=(34, 139, 34))
img.save('/tmp/test_plant.jpg')
print("✅ Test image created: /tmp/test_plant.jpg")
PYTHON_SCRIPT

echo ""
echo "Testing prediction endpoint..."
echo ""

# Test the prediction API
response=$(curl -s -X POST http://localhost:3000/api/predict \
  -F "image=@/tmp/test_plant.jpg")

echo "Response:"
echo "$response" | python3 -m json.tool 2>/dev/null || echo "$response"

echo ""
echo "=================================="

# Check if prediction was successful
if echo "$response" | grep -q '"success".*true'; then
    echo "✅ Prediction API is working!"
else
    echo "⚠️  Check the response above for errors"
fi

# Cleanup
rm -f /tmp/test_plant.jpg
