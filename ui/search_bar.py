import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk


class WallpaperSearchBar(Gtk.SearchBar):
    """
    Search bar widget that expands below the header bar.
    Emits events when the search query changes.
    """
    
    def __init__(self, search_changed_callback):
        super().__init__()
        
        self.search_entry = Gtk.SearchEntry()
        self.search_entry.set_hexpand(True)
        self.search_entry.connect("search-changed", self._on_search_changed)
        
        self.set_child(self.search_entry)
        self.set_key_capture_widget(self)
        
        self._callback = search_changed_callback

    def _on_search_changed(self, entry):
        """Called when the user types in the search box."""
        query = entry.get_text()
        self._callback(query)
