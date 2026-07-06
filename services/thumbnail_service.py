import hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

import gi
gi.require_version("GLib", "2.0")
from gi.repository import GLib

from constants import CACHE_DIR


class ThumbnailService:
    """
    Service responsible for generating and caching thumbnails asynchronously.
    It utilizes a ThreadPoolExecutor to prevent blocking the GTK UI thread.
    """

    def __init__(self):
        self._cache_dir = CACHE_DIR
        self._executor = ThreadPoolExecutor(max_workers=4)

    def _generate_cache_key(self, image_path: Path) -> str:
        """Generates a unique filename for the thumbnail based on the original file path and size."""
        # Combine path and stat modified time so updates to the file regenerate the thumbnail
        stat = image_path.stat()
        unique_string = f"{image_path.absolute()}_{stat.st_mtime}_{stat.st_size}"
        return hashlib.md5(unique_string.encode('utf-8')).hexdigest() + ".jpg"

    def get_thumbnail_path(self, image_path: Path) -> Path:
        """Returns the expected path of the thumbnail in the cache."""
        cache_filename = self._generate_cache_key(image_path)
        return self._cache_dir / cache_filename

    def generate_thumbnail_async(self, image_path: Path, target_size: tuple[int, int], callback: callable):
        """
        Asynchronously generates a thumbnail if it does not already exist.
        The callback is invoked on the main GLib thread with the Path to the thumbnail.
        """
        def task():
            try:
                thumb_path = self.get_thumbnail_path(image_path)
                
                if not thumb_path.exists():
                    # Generate thumbnail using Pillow
                    with Image.open(image_path) as img:
                        # Convert to RGB in case of RGBA/P to save as JPEG safely
                        if img.mode in ("RGBA", "P"):
                            img = img.convert("RGB")
                        
                        img.thumbnail(target_size, Image.Resampling.LANCZOS)
                        thumb_path.parent.mkdir(parents=True, exist_ok=True)
                        img.save(thumb_path, format="JPEG", quality=85)
                
                # Schedule callback on main thread
                GLib.idle_add(callback, thumb_path)
                
            except Exception as e:
                print(f"Failed to generate thumbnail for {image_path}: {e}")
                # Schedule callback with None on failure
                GLib.idle_add(callback, None)

        self._executor.submit(task)
