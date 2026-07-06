import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gio

from constants import APP_NAME
from ui.header_bar import WallpaperHeaderBar
from ui.search_bar import WallpaperSearchBar
from ui.wallpaper_grid import WallpaperGrid


from ui.preview_panel import PreviewPanel


class MainWindow(Gtk.ApplicationWindow):
    """
    The main application window for the Wallpaper Manager.
    This class handles the core UI layout and presentation.
    It follows the Single Responsibility Principle by delegating
    business logic to dedicated services.
    """

    def __init__(self, application, config_service, wallpaper_service, thumbnail_service, **kwargs):
        super().__init__(application=application, **kwargs)

        self.config_service = config_service
        self.wallpaper_service = wallpaper_service
        self.thumbnail_service = thumbnail_service

        # Basic Window Configuration
        self.set_default_size(1000, 700)
        
        self.setup_ui()

    def setup_ui(self):
        """Initializes the widgets and layout for the main window."""
        # Header Bar
        self.header_bar = WallpaperHeaderBar(self._on_search_toggled)
        self.set_titlebar(self.header_bar)
        
        # Main Layout Box
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        
        # Search Bar
        self.search_bar = WallpaperSearchBar(self._on_search_changed)
        main_box.append(self.search_bar)
        
        # Paned Layout (Grid on Left, Preview on Right)
        self.paned = Gtk.Paned(orientation=Gtk.Orientation.HORIZONTAL)
        self.paned.set_vexpand(True)
        self.paned.set_position(700) # Give 700px to grid initially
        
        # Grid
        self.wallpaper_grid = WallpaperGrid(
            wallpaper_service=self.wallpaper_service,
            thumbnail_service=self.thumbnail_service,
            on_card_selected_callback=self._on_wallpaper_selected
        )
        self.paned.set_start_child(self.wallpaper_grid)
        
        # Preview Panel
        self.preview_panel = PreviewPanel(apply_callback=self._on_apply_wallpaper)
        self.paned.set_end_child(self.preview_panel)
        
        main_box.append(self.paned)
        self.set_child(main_box)
        
        # Load data
        self.wallpaper_grid.load_wallpapers()

    def _on_search_toggled(self, button):
        """Shows or hides the search bar."""
        self.search_bar.set_search_mode(button.get_active())
        if button.get_active():
            pass

    def _on_search_changed(self, query):
        """Passes the search query to the grid."""
        self.wallpaper_grid.apply_filter(query)

    def _on_wallpaper_selected(self, wallpaper):
        """Handles selection of a wallpaper."""
        self.preview_panel.update_preview(wallpaper)

    def _on_apply_wallpaper(self, wallpaper):
        """Handles applying the selected wallpaper."""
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
