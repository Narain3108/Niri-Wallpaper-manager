import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gio, GLib, Gdk

from constants import APP_ID, APP_NAME
from ui.main_window import MainWindow

from services.config_service import ConfigService
from services.wallpaper_service import WallpaperService
from services.thumbnail_service import ThumbnailService


class WallpaperManagerApp(Gtk.Application):
    """
    The main GTK Application instance for the Wallpaper Manager.
    Responsible for application lifecycle, instantiating services,
    and managing the main window.
    """

    def __init__(self):
        super().__init__(
            application_id=APP_ID,
            flags=Gio.ApplicationFlags.FLAGS_NONE
        )
        self.window = None
        
        # Initialize Core Services (Domain Logic)
        self.config_service = ConfigService()
        self.wallpaper_service = WallpaperService()
        self.thumbnail_service = ThumbnailService()
        
        # Set application-wide GLib prgname for window managers
        GLib.set_prgname(APP_NAME)
        
        # Load CSS
        self._load_css()

    def _load_css(self):
        """Loads and applies the stylesheet globally."""
        provider = Gtk.CssProvider()
        import os
        css_path = os.path.join(os.path.dirname(__file__), "style.css")
        if os.path.exists(css_path):
            provider.load_from_path(css_path)
            Gtk.StyleContext.add_provider_for_display(
                Gdk.Display.get_default(),
                provider,
                Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )
        else:
            print(f"Warning: CSS file not found at {css_path}")

    def do_activate(self):
        """
        Called when the application is activated.
        This is where we initialize and present the main window.
        """
        if not self.window:
            self.window = MainWindow(
                application=self,
                config_service=self.config_service,
                wallpaper_service=self.wallpaper_service,
                thumbnail_service=self.thumbnail_service
            )
            
        self.window.present()
