# NBA 2K Box Score Labeling Environment

A complete local labeling environment for NBA 2K box score screenshots using Label Studio and Python. This system automatically generates predefined bounding boxes for stat fields and exports annotations in YOLOv8 format.

## Features

- 🏀 **Automatic Task Generation**: Predefined bounding boxes for all NBA stat fields
- 🖼️ **Local Image Server**: Simple HTTP server to serve box score screenshots
- 🏷️ **Label Studio Integration**: Web-based labeling interface
- 📊 **YOLO Export**: Export labeled data in YOLOv8 format for training
- 🔧 **Modular Design**: Easy to customize and extend

## Quick Start

### 1. Installation

```bash
# Clone or download this repository
cd label-studio

# Install dependencies
pip install -r requirements.txt
```

### 2. Add Your Images

Place your NBA 2K box score screenshots in the `./boxscore_images/` directory:

```bash
mkdir -p boxscore_images
# Copy your .jpg, .png, .bmp, or .tiff files here
```

### 3. Start the Environment

```bash
python start_environment.py
```

This will:
- Create necessary directories
- Generate Label Studio tasks with predefined bounding boxes
- Start the image server on `http://localhost:8000`
- Start Label Studio on `http://localhost:8080`

### 4. Access Label Studio

- Open your browser to `http://localhost:8080`
- Login with:
  - Username: `admin`
  - Password: `admin`

## Manual Setup (Alternative)

If you prefer to run components separately:

### 1. Generate Tasks

```bash
python task_generator.py
```

This creates JSON task files in `./labelstudio_tasks/` with predefined bounding boxes.

### 2. Start Image Server

```bash
cd boxscore_images
python -m http.server 8000
```

### 3. Start Label Studio

```bash
label-studio start --host localhost --port 8080 --username admin --password admin
```

## Label Studio Configuration

### Import Tasks

1. Create a new project in Label Studio
2. Go to **Settings** → **Labeling Interface**
3. Copy and paste the contents of `labelstudio_config.xml`
4. Save the configuration
5. Go to **Import** and upload the JSON files from `./labelstudio_tasks/`

### Labeling Interface

The configuration includes RectangleLabels for all NBA stat fields:

**Player Information:**
- `player_name`, `team`, `position`

**Main Statistics:**
- `pts`, `reb`, `ast`, `stl`, `blk`, `to`

**Field Goal Statistics:**
- `fgm`, `fga`, `fg_pct`

**Three Point Statistics:**
- `3pm`, `3pa`, `3p_pct`

**Free Throw Statistics:**
- `ftm`, `fta`, `ft_pct`

**Additional Statistics:**
- `min`, `plus_minus`, `fouls`, `off_reb`, `def_reb`, `tot_reb`
- `assists`, `steals`, `blocks`, `turnovers`, `personal_fouls`
- `technical_fouls`, `ejections`

## Customizing Bounding Boxes

Edit the `generate_regions()` function in `task_generator.py` to adjust the predefined bounding box positions:

```python
def generate_regions() -> List[Dict[str, Any]]:
    # Format: [x, y, width, height, label]
    regions = [
        [50, 100, 200, 30, "player_name"],  # Adjust coordinates as needed
        [50, 140, 80, 25, "team"],
        # ... add more regions
    ]
    return regions
```

## Exporting to YOLO Format

After labeling in Label Studio:

1. Export your project as JSON from Label Studio
2. Run the export script:

```bash
python export_to_yolo.py path/to/exported_annotations.json
```

This creates:
- YOLO format `.txt` files in `./yolo_annotations/`
- `classes.txt` with class names for training

### YOLO Format

Each annotation file contains lines in the format:
```
<class_id> <x_center> <y_center> <width> <height>
```

Where all values are normalized between 0 and 1.

## Directory Structure

```
label-studio/
├── boxscore_images/          # Your NBA 2K screenshots
├── labelstudio_tasks/        # Generated JSON tasks
├── yolo_annotations/         # Exported YOLO format files
├── task_generator.py         # Task generation script
├── export_to_yolo.py         # YOLO export script
├── start_environment.py      # Complete environment starter
├── labelstudio_config.xml    # Label Studio configuration
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Troubleshooting

### Port Already in Use

If ports 8000 or 8080 are already in use:

```bash
# Kill processes using the ports
lsof -ti:8000 | xargs kill -9
lsof -ti:8080 | xargs kill -9
```

### Label Studio Not Starting

```bash
# Check if Label Studio is installed
pip list | grep label-studio

# Reinstall if needed
pip uninstall label-studio
pip install label-studio==1.9.2
```

### Images Not Loading

1. Ensure the image server is running on port 8000
2. Check that image URLs in tasks point to `http://localhost:8000/<filename>`
3. Verify images are in the `./boxscore_images/` directory

### Bounding Boxes Don't Match

1. Adjust coordinates in `generate_regions()` function
2. Regenerate tasks: `python task_generator.py`
3. Re-import tasks in Label Studio

## Advanced Usage

### Batch Processing

```bash
# Generate tasks for specific image directory
python task_generator.py --images-dir /path/to/images --output-dir /path/to/tasks

# Export with custom paths
python export_to_yolo.py annotations.json --output-dir /path/to/yolo --image-dir /path/to/images
```

### Custom Label Configuration

Modify `labelstudio_config.xml` to add new labels or change colors:

```xml
<Label value="new_stat" background="#FF0000"/>
```

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License. 