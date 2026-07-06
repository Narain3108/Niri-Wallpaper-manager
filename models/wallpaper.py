from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class Wallpaper:
    """
    Represents a single wallpaper file and its associated metadata.
    This is a pure data class with no business or UI logic.
    """
    path: Path
    filename: str
    width: int
    height: int
    file_size_bytes: int
    last_modified: float
    thumbnail_path: Optional[Path] = None

    @property
    def resolution_str(self) -> str:
        """Returns the resolution as a formatted string."""
        if self.width == 0 or self.height == 0:
            return "Unknown"
        return f"{self.width}x{self.height}"

    @property
    def file_size_mb(self) -> float:
        """Returns the file size in Megabytes."""
        return self.file_size_bytes / (1024 * 1024)

    @property
    def formatted_size(self) -> str:
        """Returns a human-readable file size string."""
        return f"{self.file_size_mb:.2f} MB"
