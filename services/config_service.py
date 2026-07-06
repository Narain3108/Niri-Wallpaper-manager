import json
import os
from pathlib import Path
from typing import Dict, Any

from constants import CONFIG_FILE


class ConfigService:
    """
    Service responsible for reading and writing application settings.
    Saves and loads state (e.g., currently applied wallpaper) to config.json.
    """

    def __init__(self):
        self._config_path = CONFIG_FILE
        self._config_data: Dict[str, Any] = {}
        self._load_config()

    def _load_config(self):
        """Loads the configuration from disk, or initializes default settings if it doesn't exist."""
        if self._config_path.exists():
            try:
                with open(self._config_path, "r", encoding="utf-8") as f:
                    self._config_data = json.load(f)
            except json.JSONDecodeError:
                self._config_data = self._get_default_config()
                self._save_config()
        else:
            self._config_data = self._get_default_config()
            self._save_config()

    def _save_config(self):
        """Saves the current configuration state to disk."""
        # Ensure directory exists just in case
        self._config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self._config_path, "w", encoding="utf-8") as f:
            json.dump(self._config_data, f, indent=4)

    def _get_default_config(self) -> Dict[str, Any]:
        """Provides the default configuration layout."""
        return {
            "current_wallpaper": None,
            "theme": "dark"
        }

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieves a configuration value by key."""
        return self._config_data.get(key, default)

    def set(self, key: str, value: Any):
        """Sets a configuration value and immediately saves it to disk."""
        self._config_data[key] = value
        self._save_config()

    def get_current_wallpaper(self) -> str | None:
        """Helper to get the current applied wallpaper path."""
        return self.get("current_wallpaper")

    def set_current_wallpaper(self, path: str):
        """Helper to set the current applied wallpaper path."""
        self.set("current_wallpaper", path)
