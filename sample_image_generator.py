#!/usr/bin/env python3
"""
Sample Image Generator for NBA 2K Box Score Labeling
Creates sample box score images for testing the labeling environment.
"""

import os
from PIL import Image, ImageDraw, ImageFont
import random


def create_sample_boxscore_image(filename: str, width: int = 800, height: int = 600) -> None:
    """
    Create a sample NBA 2K box score image for testing.
    """
    # Create a new image with white background
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    # Try to use a default font, fallback to basic if not available
    try:
        font_large = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
        font_medium = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 18)
        font_small = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 14)
    except:
        try:
            font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
            font_medium = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
            font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()
    
    # Draw header
    draw.text((50, 50), "NBA 2K Box Score", fill='black', font=font_large)
    draw.line([(50, 80), (750, 80)], fill='black', width=2)
    
    # Player information section
    draw.text((50, 100), "Player Name: LeBron James", fill='black', font=font_medium)
    draw.text((50, 140), "Team: Lakers", fill='black', font=font_medium)
    draw.text((50, 170), "Position: SF", fill='black', font=font_medium)
    
    # Stats section
    stats = [
        ("PTS", "28"),
        ("REB", "8"),
        ("AST", "12"),
        ("STL", "2"),
        ("BLK", "1"),
        ("TO", "3"),
        ("FGM", "10"),
        ("FGA", "18"),
        ("FG%", "55.6"),
        ("3PM", "2"),
        ("3PA", "5"),
        ("3P%", "40.0"),
        ("FTM", "6"),
        ("FTA", "8"),
        ("FT%", "75.0"),
        ("MIN", "35"),
        ("+/-", "+15"),
        ("FOULS", "2"),
        ("OFF REB", "1"),
        ("DEF REB", "7"),
        ("TOT REB", "8"),
        ("ASSISTS", "12"),
        ("STEALS", "2"),
        ("BLOCKS", "1"),
        ("TURNOVERS", "3"),
        ("PERSONAL FOULS", "2"),
        ("TECHNICAL FOULS", "0"),
        ("EJECTIONS", "0")
    ]
    
    # Draw stats in two columns
    x_left = 50
    x_right = 200
    y_start = 220
    y_spacing = 30
    
    for i, (stat, value) in enumerate(stats):
        if i < len(stats) // 2:
            x = x_left
            y = y_start + (i * y_spacing)
        else:
            x = x_right
            y = y_start + ((i - len(stats) // 2) * y_spacing)
        
        # Draw stat label
        draw.text((x, y), f"{stat}:", fill='blue', font=font_small)
        # Draw stat value
        draw.text((x + 80, y), value, fill='black', font=font_small)
    
    # Draw some decorative elements
    draw.rectangle([(40, 90), (760, 580)], outline='gray', width=1)
    
    # Add some random noise to make it look more realistic
    for _ in range(50):
        x = random.randint(0, width-1)
        y = random.randint(0, height-1)
        draw.point((x, y), fill='lightgray')
    
    # Save the image
    image.save(filename)
    print(f"Created sample image: {filename}")


def generate_sample_images(count: int = 5, output_dir: str = "./boxscore_images") -> None:
    """
    Generate multiple sample box score images for testing.
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate sample images
    for i in range(count):
        filename = os.path.join(output_dir, f"sample_boxscore_{i+1:02d}.png")
        create_sample_boxscore_image(filename)
    
    print(f"\nGenerated {count} sample images in {output_dir}")
    print("You can now test the labeling environment with these images!")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate sample NBA 2K box score images")
    parser.add_argument("--count", type=int, default=5, 
                       help="Number of sample images to generate")
    parser.add_argument("--output-dir", default="./boxscore_images", 
                       help="Directory to save sample images")
    
    args = parser.parse_args()
    
    generate_sample_images(args.count, args.output_dir)


if __name__ == "__main__":
    main() 