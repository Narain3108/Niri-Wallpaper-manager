import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from ui.wallpaper_grid import WallpaperGrid


class MainWindow(Gtk.ApplicationWindow):
    """
    The main application window for the Wallpaper Manager.
    Designed as a compact, centered popup utility.
    """

    def __init__(self, application, config_service, wallpaper_service, thumbnail_service, **kwargs):
        super().__init__(application=application, **kwargs)

        self.config_service = config_service
        self.wallpaper_service = wallpaper_service
        self.thumbnail_service = thumbnail_service

        # Compact Window Configuration
        self.set_default_size(740, 320)
        self.set_decorated(False)
        self.add_css_class("utility-window")
        
        self.setup_ui()

    def setup_ui(self):
        """Initializes the layout containing only the grid."""
        # Main Layout Box
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        main_box.add_css_class("main-box")
        
        # Grid
        self.wallpaper_grid = WallpaperGrid(
            wallpaper_service=self.wallpaper_service,
            thumbnail_service=self.thumbnail_service,
            on_card_selected_callback=self._on_apply_wallpaper
        )
        main_box.append(self.wallpaper_grid)
        
        self.set_child(main_box)
        
        # Load data
        self.wallpaper_grid.load_wallpapers()

    def _on_apply_wallpaper(self, wallpaper):
        """Handles applying the selected wallpaper and closing the utility."""
        # Save to config
        self.config_service.set_current_wallpaper(str(wallpaper.path))
        print(f"Set active wallpaper to: {wallpaper.path}")
        
        # Kill existing swaybg instances
        import subprocess
        try:
            subprocess.run(["killall", "swaybg"], check=False)
        except Exception:
            pass
            
        # Launch new swaybg
        try:
            subprocess.Popen(
                ["swaybg", "-i", str(wallpaper.path), "-m", "fill"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except FileNotFoundError:
            print("Error: swaybg is not installed or not in PATH.")
            
        # Close the utility window
        self.close()
