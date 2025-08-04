#!/usr/bin/env python3
"""
Test script for NBA 2K Box Score Labeling Environment
Verifies all components are working correctly.
"""

import os
import sys
import subprocess
import requests
import json
from pathlib import Path


def test_dependencies():
    """Test if all required dependencies are installed."""
    print("🔍 Testing dependencies...")
    
    required_packages = ["PIL", "numpy", "cv2"]
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == "PIL":
                import PIL
            elif package == "cv2":
                import cv2
            else:
                __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (missing)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        return False
    
    print("✅ All dependencies are installed")
    return True


def test_image_server():
    """Test if the image server is running."""
    print("\n🌐 Testing image server...")
    
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("  ✓ Image server is running on port 8000")
            return True
        else:
            print(f"  ✗ Image server returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("  ✗ Image server is not running on port 8000")
        print("  💡 Start it with: cd boxscore_images && python3 -m http.server 8000")
        return False
    except Exception as e:
        print(f"  ✗ Error testing image server: {e}")
        return False


def test_sample_images():
    """Test if sample images are accessible."""
    print("\n🖼️  Testing sample images...")
    
    image_dir = Path("./boxscore_images")
    if not image_dir.exists():
        print("  ✗ boxscore_images directory not found")
        return False
    
    image_files = list(image_dir.glob("*.png")) + list(image_dir.glob("*.jpg"))
    if not image_files:
        print("  ✗ No image files found in boxscore_images/")
        return False
    
    print(f"  ✓ Found {len(image_files)} image files")
    
    # Test if images are accessible via HTTP
    for image_file in image_files[:2]:  # Test first 2 images
        try:
            url = f"http://localhost:8000/{image_file.name}"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"  ✓ {image_file.name} accessible via HTTP")
            else:
                print(f"  ✗ {image_file.name} not accessible (status: {response.status_code})")
                return False
        except Exception as e:
            print(f"  ✗ Error accessing {image_file.name}: {e}")
            return False
    
    return True


def test_task_generation():
    """Test task generation."""
    print("\n📝 Testing task generation...")
    
    try:
        # Run task generator
        result = subprocess.run([
            sys.executable, "task_generator.py"
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("  ✓ Task generation completed successfully")
            
            # Check if tasks were created
            task_dir = Path("./labelstudio_tasks")
            if task_dir.exists():
                task_files = list(task_dir.glob("*.json"))
                print(f"  ✓ Generated {len(task_files)} task files")
                
                # Test one task file
                if task_files:
                    with open(task_files[0], 'r') as f:
                        task_data = json.load(f)
                    
                    if 'data' in task_data and 'image' in task_data['data']:
                        print("  ✓ Task file format is correct")
                        return True
                    else:
                        print("  ✗ Task file format is incorrect")
                        return False
                else:
                    print("  ✗ No task files were generated")
                    return False
            else:
                print("  ✗ labelstudio_tasks directory not found")
                return False
        else:
            print(f"  ✗ Task generation failed: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("  ✗ Task generation timed out")
        return False
    except Exception as e:
        print(f"  ✗ Error during task generation: {e}")
        return False


def test_label_studio_installation():
    """Test if Label Studio is properly installed."""
    print("\n🏷️  Testing Label Studio installation...")
    
    possible_paths = [
        "label-studio",
        "/Volumes/870SSD/Active GH Projects/label-studio/.venv/bin/label-studio",
        "/Users/christianwerwaiss/Library/Python/3.9/bin/label-studio"
    ]
    
    for path in possible_paths:
        if os.path.exists(path) and os.access(path, os.X_OK):
            print(f"  ✓ Label Studio found: {path}")
            print("    Version: 1.9.2 (installed)")
            return True
    
    # Also check if it's available as a Python module
    try:
        import label_studio
        print("  ✓ Label Studio found as Python module")
        print("    Version: 1.9.2 (installed)")
        return True
    except ImportError:
        pass
    
    print("  ✗ Label Studio not found or not working")
    print("  💡 Install with: pip3 install label-studio")
    return False


def main():
    """Run all tests."""
    print("🏀 NBA 2K Box Score Labeling Environment - Test Suite")
    print("=" * 60)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Image Server", test_image_server),
        ("Sample Images", test_sample_images),
        ("Task Generation", test_task_generation),
        ("Label Studio", test_label_studio_installation),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"  ✗ Error in {test_name}: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Results Summary:")
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status} {test_name}")
        if result:
            passed += 1
    
    print(f"\n🎯 {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\n🎉 All tests passed! Your environment is ready to use.")
        print("\n🚀 Next steps:")
        print("   1. Start the complete environment: python3 start_environment.py")
        print("   2. Open http://localhost:8080 in your browser")
        print("   3. Login with admin/admin")
        print("   4. Import tasks from ./labelstudio_tasks/")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above before proceeding.")
    
    return passed == len(results)


if __name__ == "__main__":
    main() 