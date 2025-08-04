#!/usr/bin/env python3
"""
Task Generator for NBA 2K Box Score Labeling
Generates Label Studio tasks with predefined bounding boxes for stat fields.
"""

import os
import json
import glob
from PIL import Image
from typing import List, Dict, Tuple, Any
import argparse


def generate_regions() -> List[Dict[str, Any]]:
    """
    Generate predefined regions for NBA 2K box score stat fields.
    Returns regions in absolute pixel coordinates.
    """
    # These are example regions - adjust based on your actual box score layout
    # Format: [x, y, width, height, label]
    regions = [
        # Player name and basic info (top section)
        [50, 100, 200, 30, "player_name"],
        [50, 140, 80, 25, "team"],
        [50, 170, 60, 25, "position"],
        
        # Main stats (left column)
        [50, 220, 60, 25, "pts"],
        [50, 250, 60, 25, "reb"],
        [50, 280, 60, 25, "ast"],
        [50, 310, 60, 25, "stl"],
        [50, 340, 60, 25, "blk"],
        [50, 370, 60, 25, "to"],
        [50, 400, 60, 25, "fgm"],
        [50, 430, 60, 25, "fga"],
        [50, 460, 60, 25, "fg_pct"],
        [50, 490, 60, 25, "3pm"],
        [50, 520, 60, 25, "3pa"],
        [50, 550, 60, 25, "3p_pct"],
        [50, 580, 60, 25, "ftm"],
        [50, 610, 60, 25, "fta"],
        [50, 640, 60, 25, "ft_pct"],
        
        # Additional stats (right column)
        [200, 220, 60, 25, "min"],
        [200, 250, 60, 25, "plus_minus"],
        [200, 280, 60, 25, "fouls"],
        [200, 310, 60, 25, "off_reb"],
        [200, 340, 60, 25, "def_reb"],
        [200, 370, 60, 25, "tot_reb"],
        [200, 400, 60, 25, "assists"],
        [200, 430, 60, 25, "steals"],
        [200, 460, 60, 25, "blocks"],
        [200, 490, 60, 25, "turnovers"],
        [200, 520, 60, 25, "personal_fouls"],
        [200, 550, 60, 25, "technical_fouls"],
        [200, 580, 60, 25, "ejections"],
    ]
    
    return regions


def convert_to_relative_coordinates(
    regions: List[Dict[str, Any]], 
    image_width: int, 
    image_height: int
) -> List[Dict[str, Any]]:
    """
    Convert absolute pixel coordinates to Label Studio's relative format (percentages).
    """
    relative_regions = []
    
    for region in regions:
        x, y, width, height, label = region
        
        # Convert to percentages
        rel_x = (x / image_width) * 100
        rel_y = (y / image_height) * 100
        rel_width = (width / image_width) * 100
        rel_height = (height / image_height) * 100
        
        relative_regions.append({
            "x": round(rel_x, 2),
            "y": round(rel_y, 2),
            "width": round(rel_width, 2),
            "height": round(rel_height, 2),
            "label": label
        })
    
    return relative_regions


def create_label_studio_task(
    image_filename: str, 
    regions: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Create a Label Studio task format with the given image and regions.
    """
    # Create result annotations for each region
    results = []
    for region in regions:
        result = {
            "id": f"region_{len(results)}",
            "type": "rectanglelabels",
            "value": {
                "x": region["x"],
                "y": region["y"],
                "width": region["width"],
                "height": region["height"],
                "rectanglelabels": [region["label"]]
            },
            "origin": "manual"
        }
        results.append(result)
    
    # Create the task
    task = {
        "data": {
            "image": f"http://localhost:8000/{image_filename}"
        },
        "annotations": [
            {
                "id": 1,
                "completed_by": 1,
                "result": results,
                "was_cancelled": False,
                "ground_truth": False,
                "created_at": "2024-01-01T00:00:00.000000Z",
                "updated_at": "2024-01-01T00:00:00.000000Z",
                "lead_time": 0.0,
                "prediction": {},
                "result_count": 0,
                "task_id": 1,
                "comment_count": 0,
                "last_comment": None,
                "project": 1,
                "updated_by": 1,
                "parent_prediction": None,
                "parent_annotation": None,
                "last_created_by": None
            }
        ],
        "predictions": [],
        "meta": {},
        "created_at": "2024-01-01T00:00:00.000000Z",
        "updated_at": "2024-01-01T00:00:00.000000Z",
        "inner_id": 1,
        "total_annotations": 1,
        "cancelled_annotations": 0,
        "total_predictions": 0,
        "comment_count": 0,
        "unresolved_comment_count": 0,
        "last_comment": None,
        "project": 1,
        "updated_by": 1,
        "comment_authors": []
    }
    
    return task


def generate_tasks(
    images_dir: str = "./boxscore_images",
    output_dir: str = "./labelstudio_tasks"
) -> None:
    """
    Generate Label Studio tasks for all images in the specified directory.
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Get all image files
    image_extensions = ["*.jpg", "*.jpeg", "*.png", "*.bmp", "*.tiff"]
    image_files = []
    
    for ext in image_extensions:
        image_files.extend(glob.glob(os.path.join(images_dir, ext)))
        image_files.extend(glob.glob(os.path.join(images_dir, ext.upper())))
    
    if not image_files:
        print(f"No image files found in {images_dir}")
        return
    
    print(f"Found {len(image_files)} image files")
    
    # Get predefined regions
    regions = generate_regions()
    
    # Process each image
    for image_path in image_files:
        try:
            # Get image dimensions
            with Image.open(image_path) as img:
                width, height = img.size
            
            # Convert regions to relative coordinates
            relative_regions = convert_to_relative_coordinates(regions, width, height)
            
            # Create Label Studio task
            image_filename = os.path.basename(image_path)
            task = create_label_studio_task(image_filename, relative_regions)
            
            # Save task to JSON file
            task_filename = os.path.splitext(image_filename)[0] + ".json"
            task_path = os.path.join(output_dir, task_filename)
            
            with open(task_path, 'w') as f:
                json.dump(task, f, indent=2)
            
            print(f"Generated task: {task_filename}")
            
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
    
    print(f"\nGenerated {len(image_files)} tasks in {output_dir}")


def main():
    parser = argparse.ArgumentParser(description="Generate Label Studio tasks for NBA 2K box scores")
    parser.add_argument("--images-dir", default="./boxscore_images", 
                       help="Directory containing box score images")
    parser.add_argument("--output-dir", default="./labelstudio_tasks", 
                       help="Directory to save generated tasks")
    
    args = parser.parse_args()
    
    generate_tasks(args.images_dir, args.output_dir)


if __name__ == "__main__":
    main() 