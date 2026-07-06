import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from constants import APP_NAME


class WallpaperHeaderBar(Gtk.HeaderBar):
    """
    Custom HeaderBar for the main window.
    Contains the application title and a search toggle button.
    """
    
    def __init__(self, search_button_callback):
        super().__init__()
        
        # Set Title
        self.set_title_widget(Gtk.Label(label=APP_NAME, css_classes=["title"]))
        self.set_show_title_buttons(True)
        
        # Search Button
        self.search_button = Gtk.ToggleButton()
        self.search_button.set_icon_name("system-search-symbolic")
        self.search_button.set_tooltip_text("Search Wallpapers")
        self.search_button.connect("toggled", search_button_callback)
        
        self.pack_start(self.search_button)
