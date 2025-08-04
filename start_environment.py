#!/usr/bin/env python3
"""
Start the complete NBA 2K Box Score labeling environment
This script starts the image server and Label Studio in separate processes
"""

import os
import sys
import subprocess
import time
import signal
import threading
from pathlib import Path


def create_directories():
    """Create necessary directories if they don't exist."""
    directories = [
        "./boxscore_images",
        "./labelstudio_tasks", 
        "./yolo_annotations"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Directory ready: {directory}")


def start_image_server():
    """Start the HTTP image server."""
    print("Starting HTTP image server on port 8000...")
    
    # Change to the boxscore_images directory
    os.chdir("./boxscore_images")
    
    # Start the server
    try:
        subprocess.run([
            sys.executable, "-m", "http.server", "8000"
        ], check=True)
    except KeyboardInterrupt:
        print("\nImage server stopped.")
    except Exception as e:
        print(f"Error starting image server: {e}")


def start_label_studio():
    """Start Label Studio."""
    print("Starting Label Studio...")
    
    # Try to find label-studio executable
    label_studio_path = None
    possible_paths = [
        "label-studio",  # This will work if in PATH or virtual environment
        "/Volumes/870SSD/Active GH Projects/label-studio/.venv/bin/label-studio",
        "/Users/christianwerwaiss/Library/Python/3.9/bin/label-studio",
        "python3", "-m", "label_studio"
    ]
    
    for path in possible_paths:
        try:
            if isinstance(path, str):
                result = subprocess.run([path, "--version"], capture_output=True, text=True)
                if result.returncode == 0:
                    label_studio_path = [path]
                    break
            else:
                result = subprocess.run([*path, "--version"], capture_output=True, text=True)
                if result.returncode == 0:
                    label_studio_path = path
                    break
        except:
            continue
    
    if not label_studio_path:
        print("Error: Could not find label-studio executable")
        print("Please install label-studio: pip3 install label-studio")
        return
    
    try:
        subprocess.run([
            *label_studio_path, "start", 
            "--host", "localhost",
            "--port", "8080",
            "--username", "admin",
            "--password", "admin"
        ], check=True)
    except KeyboardInterrupt:
        print("\nLabel Studio stopped.")
    except Exception as e:
        print(f"Error starting Label Studio: {e}")


def check_dependencies():
    """Check if required packages are installed."""
    package_checks = [
        ("label-studio", "label_studio"),
        ("Pillow", "PIL")
    ]
    
    for package_name, import_name in package_checks:
        try:
            __import__(import_name)
            print(f"✓ {package_name} is installed")
        except ImportError:
            print(f"✗ {package_name} is not installed")
            print(f"  Install with: pip install {package_name}")
            return False
    
    return True


def main():
    """Main function to start the labeling environment."""
    print("🏀 NBA 2K Box Score Labeling Environment")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("\nPlease install missing dependencies and try again.")
        return
    
    # Create directories
    create_directories()
    
    # Check if images exist
    image_files = list(Path("./boxscore_images").glob("*"))
    image_files = [f for f in image_files if f.suffix.lower() in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']]
    
    if not image_files:
        print("\n⚠️  No images found in ./boxscore_images/")
        print("   Please add your box score screenshots to this directory.")
        print("   Supported formats: JPG, PNG, BMP, TIFF")
    
    print(f"\n📁 Found {len(image_files)} image files")
    
    # Generate tasks if images exist
    if image_files:
        print("\n🔄 Generating Label Studio tasks...")
        try:
            subprocess.run([
                sys.executable, "task_generator.py"
            ], check=True)
            print("✓ Tasks generated successfully")
        except subprocess.CalledProcessError as e:
            print(f"✗ Error generating tasks: {e}")
            return
    
    print("\n🚀 Starting services...")
    print("   Image Server: http://localhost:8000")
    print("   Label Studio: http://localhost:8080")
    print("   Username: bodegacatsgc@gmail.com")
    print("   Password: (use the password you set during initialization)")
    print("\nPress Ctrl+C to stop all services")
    
    # Start services in separate threads
    image_server_thread = threading.Thread(target=start_image_server, daemon=True)
    label_studio_thread = threading.Thread(target=start_label_studio, daemon=True)
    
    try:
        # Start image server first
        image_server_thread.start()
        time.sleep(2)  # Give it time to start
        
        # Start Label Studio
        label_studio_thread.start()
        
        # Keep main thread alive
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n🛑 Stopping services...")
        print("✓ Environment stopped")


if __name__ == "__main__":
    main() 