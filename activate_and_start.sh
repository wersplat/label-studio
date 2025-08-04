#!/bin/bash

# NBA 2K Box Score Labeling Environment - Activation and Start Script

echo "🏀 Activating NBA 2K Box Score Labeling Environment"
echo "=================================================="

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Creating one..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Check if dependencies are installed
echo "📦 Checking dependencies..."
if ! python -c "import label_studio, PIL, numpy, cv2" 2>/dev/null; then
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
else
    echo "✅ Dependencies already installed"
fi

# Run basic test to verify everything is working
echo "🧪 Running environment tests..."
python test_basic.py

# Ask user if they want to start the environment
echo ""
read -p "🚀 Start the labeling environment now? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Starting labeling environment..."
    python start_environment.py
else
    echo ""
    echo "💡 To start later, run:"
    echo "   source .venv/bin/activate"
    echo "   python start_environment.py"
fi 