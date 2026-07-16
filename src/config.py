"""
=========================================================
CloudFly Engine
Configuration File
=========================================================
Edit only this file to change project-wide settings.
"""

from pathlib import Path

# =========================================================
# PROJECT INFO
# =========================================================

ENGINE_NAME = "CloudFly Engine"
ENGINE_VERSION = "1.0.0"

# =========================================================
# WINDOW SETTINGS
# =========================================================

WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080

WINDOW_SIZE = (WINDOW_WIDTH, WINDOW_HEIGHT)

WINDOW_TITLE = "CloudFly - MedWiz Intro Engine"

FPS = 60

# =========================================================
# EXPORT SETTINGS
# =========================================================

EXPORT_FPS = 30

EXPORT_WIDTH = 1920
EXPORT_HEIGHT = 1080

EXPORT_SIZE = (EXPORT_WIDTH, EXPORT_HEIGHT)

VIDEO_NAME = "medwiz_intro.mp4"

# =========================================================
# ANIMATION SETTINGS
# =========================================================

ANIMATION_DURATION = 15          # seconds

TOTAL_FRAMES = EXPORT_FPS * ANIMATION_DURATION

# =========================================================
# CAMERA SETTINGS
# =========================================================

INITIAL_CAMERA_X = 0.0
INITIAL_CAMERA_Y = 0.0

INITIAL_ZOOM = 1.0

MIN_ZOOM = 0.2
MAX_ZOOM = 20.0

CAMERA_MOVE_SPEED = 12.0

CAMERA_ZOOM_SPEED = 0.05

# =========================================================
# CLOUD SETTINGS
# =========================================================

HERO_CLOUD_COUNT = 25

SIDE_CLOUD_COUNT = 20

BOTTOM_CLOUD_COUNT = 12

CEILING_CLOUD_COUNT = 12

WISPY_CLOUD_COUNT = 18

# =========================================================
# DEBUG OPTIONS
# =========================================================

SHOW_FPS = True

SHOW_GRID = False

SHOW_CAMERA_INFO = True

BACKGROUND_COLOR = (15, 20, 28)

# =========================================================
# PATHS
# =========================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = ROOT_DIR / "assets"

OUTPUT_DIR = ROOT_DIR / "output"

FRAMES_DIR = OUTPUT_DIR / "frames"

VIDEOS_DIR = OUTPUT_DIR / "videos"

# =========================================================
# ASSET FOLDERS
# =========================================================

MAP_DIR = ASSETS_DIR / "map"

SKY_DIR = ASSETS_DIR / "sky"

HERO_DIR = ASSETS_DIR / "hero"

SIDE_DIR = ASSETS_DIR / "side"

BOTTOM_DIR = ASSETS_DIR / "bottom"

CEILING_DIR = ASSETS_DIR / "ceiling"

WISPY_DIR = ASSETS_DIR / "wispy"

# =========================================================
# IMAGE FORMATS
# =========================================================

SUPPORTED_IMAGE_FORMATS = [
    ".png",
    ".jpg",
    ".jpeg",
    ".webp"
]

# =========================================================
# RENDER ORDER
# Smaller value = Draw first
# =========================================================

LAYER_SKY = 0

LAYER_MAP = 10

LAYER_BOTTOM = 20

LAYER_HERO = 30

LAYER_SIDE = 40

LAYER_CEILING = 50

LAYER_WISPY = 60

LAYER_DEBUG = 100

# =========================================================
# SCENE TIMELINE
# (Frame Numbers)
# =========================================================

SCENE_WORLD_MAP = 0

SCENE_WORLD_ZOOM = 90

SCENE_ATMOSPHERE = 150

SCENE_CLOUD_ENTRY = 200

SCENE_CLOUD_FLY = 250

SCENE_DESCEND = 330

SCENE_BLUE_SKY = 400

SCENE_END = TOTAL_FRAMES