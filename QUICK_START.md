# 🏀 NBA 2K Box Score Labeling Environment - Quick Start

## ✅ Environment Status: READY TO USE

All components have been successfully installed and tested. Your labeling environment is ready!

## 🚀 Start the Environment

### Option 1: Super Easy Start (Recommended)
```bash
./activate_and_start.sh
```

This will:
- ✅ Activate the virtual environment
- ✅ Install dependencies if needed
- ✅ Run tests to verify everything works
- ✅ Start the complete environment

### Option 2: Manual Start
```bash
# Activate virtual environment and start
source .venv/bin/activate
python start_environment.py
```

This will:
- ✅ Generate tasks from your images
- ✅ Start the image server on port 8000
- ✅ Start Label Studio on port 8080

### Option 2: Manual Start
```bash
# Activate virtual environment
source .venv/bin/activate

# 1. Generate tasks (if you have images)
python task_generator.py

# 2. Start image server
cd boxscore_images && python -m http.server 8000

# 3. Start Label Studio (in another terminal)
label-studio start --host localhost --port 8080
```

## 🌐 Access Label Studio

1. **Open your browser** to: `http://localhost:8080`
2. **Login** with:
   - Username: `bodegacatsgc@gmail.com`
   - Password: (use the password you set during initialization)

## 📋 Import Tasks

1. **Create a new project** in Label Studio
2. **Go to Settings** → **Labeling Interface**
3. **Copy and paste** the contents of `labelstudio_config.xml`
4. **Save** the configuration
5. **Go to Import** and upload JSON files from `./labelstudio_tasks/`

## 🎯 What You'll See

- **Pre-defined bounding boxes** for all NBA stat fields
- **Color-coded labels** for easy identification
- **31 different stat categories** including:
  - Player info (name, team, position)
  - Main stats (pts, reb, ast, stl, blk, to)
  - Shooting stats (fgm, fga, fg%, 3pm, 3pa, 3p%, ftm, fta, ft%)
  - Additional stats (min, +/- , fouls, etc.)

## 📊 Export to YOLO

After labeling:
1. **Export** your project as JSON from Label Studio
2. **Run**: `python3 export_to_yolo.py path/to/exported_annotations.json`
3. **Get** YOLO format files in `./yolo_annotations/`

## 🧪 Test Your Setup

Run the basic test suite anytime:
```bash
python test_basic.py
```

Or run the full test suite (requires image server):
```bash
python test_environment.py
```

## 📁 Current Files

- ✅ **5 sample images** in `./boxscore_images/`
- ✅ **5 task files** in `./labelstudio_tasks/`
- ✅ **Image server** running on port 8000
- ✅ **Label Studio** ready on port 8080

## 🎉 You're Ready!

Your NBA 2K box score labeling environment is fully operational. Start labeling now! 