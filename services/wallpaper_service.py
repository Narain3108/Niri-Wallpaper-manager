import os
from pathlib import Path
from typing import List
from PIL import Image

from constants import DEFAULT_WALLPAPER_DIR
from models.wallpaper import Wallpaper


class WallpaperService:
    """
    Service responsible for finding and parsing wallpaper files from the file system.
    Extracts essential metadata such as resolution and file size.
    """

    SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

    def __init__(self):
        self._wallpaper_dir = DEFAULT_WALLPAPER_DIR

    def get_all_wallpapers(self) -> List[Wallpaper]:
        """
        Scans the wallpaper directory and returns a list of Wallpaper model objects.
        This operation might take a moment if the directory is large, but usually
        metadata extraction is fast enough for initialization.
        """
        wallpapers = []
        if not self._wallpaper_dir.exists():
            return wallpapers

        for file_path in self._wallpaper_dir.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS:
                wallpaper = self._parse_wallpaper_metadata(file_path)
                if wallpaper:
                    wallpapers.append(wallpaper)

        # Sort alphabetically by filename
        wallpapers.sort(key=lambda w: w.filename.lower())
        return wallpapers

    def _parse_wallpaper_metadata(self, file_path: Path) -> Wallpaper | None:
        """Reads file stats and basic image resolution."""
        try:
            stat = file_path.stat()
            # Fast way to get dimensions without loading the whole image into memory
            with Image.open(file_path) as img:
                width, height = img.size

            return Wallpaper(
                path=file_path,
                filename=file_path.name,
                width=width,
                height=height,
                file_size_bytes=stat.st_size,
                last_modified=stat.st_mtime
            )
        except Exception as e:
            print(f"Error reading metadata for {file_path}: {e}")
            return None
