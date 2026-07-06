import os
from pathlib import Path

# Application Metadata
APP_ID = "com.niritools.WallpaperManager"
APP_NAME = "Wallpaper Manager"
APP_VERSION = "0.1.0"

# User Directories
USER_HOME = Path.home()
PICTURES_DIR = USER_HOME / "Pictures"
DEFAULT_WALLPAPER_DIR = PICTURES_DIR / "wallpapers"

# Application Configuration and Data Directories
CONFIG_DIR = USER_HOME / ".config" / "niri-tools"
CONFIG_FILE = CONFIG_DIR / "config.json"

# Cache Directory for Thumbnails
CACHE_DIR = USER_HOME / ".cache" / "niri-tools" / "thumbnails"

# Ensure essential directories exist
os.makedirs(CONFIG_DIR, exist_ok=True)
os.makedirs(CACHE_DIR, exist_ok=True)
os.makedirs(DEFAULT_WALLPAPER_DIR, exist_ok=True)
