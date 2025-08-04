#!/bin/bash

# NBA 2K Box Score Labeling Environment Setup Script

echo "🏀 Setting up NBA 2K Box Score Labeling Environment"
echo "=================================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ and try again."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Create virtual environment (optional)
read -p "Create a virtual environment? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✓ Virtual environment created and activated"
fi

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Create directories
echo "Creating directories..."
mkdir -p boxscore_images
mkdir -p labelstudio_tasks
mkdir -p yolo_annotations

echo "✓ Directories created:"
echo "  - ./boxscore_images/ (for your NBA 2K screenshots)"
echo "  - ./labelstudio_tasks/ (for generated tasks)"
echo "  - ./yolo_annotations/ (for exported YOLO files)"

# Make scripts executable
chmod +x task_generator.py
chmod +x export_to_yolo.py
chmod +x start_environment.py

echo "✓ Scripts made executable"

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Add your NBA 2K box score screenshots to ./boxscore_images/"
echo "2. Run: python start_environment.py"
echo "3. Open http://localhost:8080 in your browser"
echo "4. Login with admin/admin"
echo ""
echo "For detailed instructions, see README.md" 