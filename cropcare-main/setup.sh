#!/bin/bash

echo "🌱 CropCare Setup & Test Script"
echo "================================"
echo ""

# Check Python
echo "Checking Python installation..."
python3 --version
if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed!"
    exit 1
fi
echo "✅ Python 3 is installed"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi
echo ""

# Activate virtual environment and install requirements
echo "Installing Python dependencies..."
source venv/bin/activate
pip install -q -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✅ Python dependencies installed"
else
    echo "❌ Failed to install Python dependencies"
    exit 1
fi
echo ""

# Check if model exists
if [ -f "trained_model.keras" ]; then
    echo "✅ Model file found: trained_model.keras"
else
    echo "❌ Model file not found: trained_model.keras"
    exit 1
fi
echo ""

# Check Node.js
echo "Checking Node.js installation..."
node --version
if [ $? -ne 0 ]; then
    echo "❌ Node.js is not installed!"
    exit 1
fi
echo "✅ Node.js is installed"
echo ""

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
    echo "✅ Node.js dependencies installed"
else
    echo "✅ Node.js dependencies already installed"
fi
echo ""

echo "================================"
echo "✅ Setup complete!"
echo ""
echo "To start the application:"
echo "  1. Activate Python venv: source venv/bin/activate"
echo "  2. Start server: npm start"
echo "  3. Open browser: http://localhost:3000"
echo ""
