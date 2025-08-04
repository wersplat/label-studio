#!/usr/bin/env python3
"""
Export Label Studio annotations to YOLOv8 format
Converts Label Studio JSON exports to YOLO .txt files
"""

import os
import json
import glob
from typing import Dict, List, Any, Tuple
import argparse


def convert_to_yolo_format(
    x: float, y: float, width: float, height: float, 
    img_width: int, img_height: int
) -> Tuple[float, float, float, float]:
    """
    Convert Label Studio relative coordinates to YOLO format.
    YOLO format: <class> <x_center> <y_center> <width> <height>
    All values are normalized between 0 and 1.
    """
    # Convert percentages to 0-1 range
    x_rel = x / 100.0
    y_rel = y / 100.0
    w_rel = width / 100.0
    h_rel = height / 100.0
    
    # Convert to YOLO format (center coordinates)
    x_center = x_rel + (w_rel / 2.0)
    y_center = y_rel + (h_rel / 2.0)
    
    return x_center, y_center, w_rel, h_rel


def get_class_id(label: str) -> int:
    """
    Map label names to class IDs for YOLO format.
    """
    label_to_id = {
        # Player Information
        "player_name": 0,
        "team": 1,
        "position": 2,
        
        # Main Statistics
        "pts": 3,
        "reb": 4,
        "ast": 5,
        "stl": 6,
        "blk": 7,
        "to": 8,
        
        # Field Goal Statistics
        "fgm": 9,
        "fga": 10,
        "fg_pct": 11,
        
        # Three Point Statistics
        "3pm": 12,
        "3pa": 13,
        "3p_pct": 14,
        
        # Free Throw Statistics
        "ftm": 15,
        "fta": 16,
        "ft_pct": 17,
        
        # Additional Statistics
        "min": 18,
        "plus_minus": 19,
        "fouls": 20,
        "off_reb": 21,
        "def_reb": 22,
        "tot_reb": 23,
        "assists": 24,
        "steals": 25,
        "blocks": 26,
        "turnovers": 27,
        "personal_fouls": 28,
        "technical_fouls": 29,
        "ejections": 30,
    }
    
    return label_to_id.get(label, -1)


def export_annotations_to_yolo(
    labelstudio_export: str,
    output_dir: str = "./yolo_annotations",
    image_dir: str = "./boxscore_images"
) -> None:
    """
    Export Label Studio annotations to YOLO format.
    """
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Load Label Studio export
    with open(labelstudio_export, 'r') as f:
        data = json.load(f)
    
    # Process each task
    for task in data:
        # Get image filename from the task
        image_url = task.get('data', {}).get('image', '')
        if not image_url:
            continue
            
        # Extract filename from URL
        image_filename = image_url.split('/')[-1]
        base_name = os.path.splitext(image_filename)[0]
        
        # Get image dimensions (you might need to load the actual image)
        # For now, we'll use a default size - you can modify this
        img_width, img_height = 800, 600  # Default size
        
        # Try to get actual image dimensions
        image_path = os.path.join(image_dir, image_filename)
        if os.path.exists(image_path):
            try:
                from PIL import Image
                with Image.open(image_path) as img:
                    img_width, img_height = img.size
            except Exception as e:
                print(f"Warning: Could not get dimensions for {image_filename}: {e}")
        
        # Get annotations
        annotations = task.get('annotations', [])
        if not annotations:
            continue
            
        # Get the first annotation (assuming single annotation per task)
        annotation = annotations[0]
        results = annotation.get('result', [])
        
        # Create YOLO format lines
        yolo_lines = []
        
        for result in results:
            if result.get('type') == 'rectanglelabels':
                value = result.get('value', {})
                
                # Get coordinates
                x = value.get('x', 0)
                y = value.get('y', 0)
                width = value.get('width', 0)
                height = value.get('height', 0)
                
                # Get label
                labels = value.get('rectanglelabels', [])
                if not labels:
                    continue
                    
                label = labels[0]
                class_id = get_class_id(label)
                
                if class_id == -1:
                    print(f"Warning: Unknown label '{label}' in {image_filename}")
                    continue
                
                # Convert to YOLO format
                x_center, y_center, w_rel, h_rel = convert_to_yolo_format(
                    x, y, width, height, img_width, img_height
                )
                
                # Create YOLO line
                yolo_line = f"{class_id} {x_center:.6f} {y_center:.6f} {w_rel:.6f} {h_rel:.6f}"
                yolo_lines.append(yolo_line)
        
        # Write YOLO annotation file
        yolo_filename = f"{base_name}.txt"
        yolo_path = os.path.join(output_dir, yolo_filename)
        
        with open(yolo_path, 'w') as f:
            f.write('\n'.join(yolo_lines))
        
        print(f"Exported: {yolo_filename} ({len(yolo_lines)} annotations)")
    
    print(f"\nExported {len(data)} tasks to {output_dir}")


def create_classes_file(output_dir: str = "./yolo_annotations") -> None:
    """
    Create classes.txt file with label names for YOLO training.
    """
    classes = [
        "player_name", "team", "position",
        "pts", "reb", "ast", "stl", "blk", "to",
        "fgm", "fga", "fg_pct",
        "3pm", "3pa", "3p_pct",
        "ftm", "fta", "ft_pct",
        "min", "plus_minus", "fouls", "off_reb", "def_reb", "tot_reb",
        "assists", "steals", "blocks", "turnovers", "personal_fouls",
        "technical_fouls", "ejections"
    ]
    
    classes_path = os.path.join(output_dir, "classes.txt")
    with open(classes_path, 'w') as f:
        for class_name in classes:
            f.write(f"{class_name}\n")
    
    print(f"Created classes.txt with {len(classes)} classes")


def main():
    parser = argparse.ArgumentParser(description="Export Label Studio annotations to YOLO format")
    parser.add_argument("labelstudio_export", help="Path to Label Studio JSON export file")
    parser.add_argument("--output-dir", default="./yolo_annotations", 
                       help="Directory to save YOLO annotations")
    parser.add_argument("--image-dir", default="./boxscore_images", 
                       help="Directory containing original images")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.labelstudio_export):
        print(f"Error: Export file {args.labelstudio_export} not found")
        return
    
    export_annotations_to_yolo(args.labelstudio_export, args.output_dir, args.image_dir)
    create_classes_file(args.output_dir)


if __name__ == "__main__":
    main() 