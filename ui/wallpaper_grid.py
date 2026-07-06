import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gio

from models.wallpaper import Wallpaper
from ui.wallpaper_card import WallpaperCard


class WallpaperGrid(Gtk.ScrolledWindow):
    """
    A scrollable grid that displays WallpaperCards.
    Uses a FlowBox to automatically wrap cards based on window width.
    """

    def __init__(self, wallpaper_service, thumbnail_service, on_card_selected_callback):
        super().__init__()
        self.set_hexpand(True)
        self.set_vexpand(True)
        self.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        
        self._wallpaper_service = wallpaper_service
        self._thumbnail_service = thumbnail_service
        self._on_card_selected_callback = on_card_selected_callback
        
        self.flowbox = Gtk.FlowBox()
        self.flowbox.set_valign(Gtk.Align.START)
        self.flowbox.set_max_children_per_line(4)
        self.flowbox.set_min_children_per_line(4)
        self.flowbox.set_selection_mode(Gtk.SelectionMode.NONE) # We handle clicks manually via activation
        self.flowbox.set_homogeneous(True)
        self.flowbox.connect("child-activated", self._on_child_activated)
        
        # Margin and spacing
        self.flowbox.set_margin_start(12)
        self.flowbox.set_margin_end(12)
        self.flowbox.set_margin_top(12)
        self.flowbox.set_margin_bottom(12)
        self.flowbox.set_row_spacing(12)
        self.flowbox.set_column_spacing(12)
        
        self.set_child(self.flowbox)
        
        self._all_wallpapers = []
        self._current_filter = ""
        
        # Set filter function for search
        self.flowbox.set_filter_func(self._filter_func)

    def load_wallpapers(self):
        """Fetches wallpapers from the service and populates the grid."""
        self._all_wallpapers = self._wallpaper_service.get_all_wallpapers()
        
        for wallpaper in self._all_wallpapers:
            card = WallpaperCard(wallpaper, self._thumbnail_service)
            self.flowbox.append(card)

    def apply_filter(self, query: str):
        """Updates the search filter."""
        self._current_filter = query.lower()
        self.flowbox.invalidate_filter()

    def _filter_func(self, child: Gtk.FlowBoxChild) -> bool:
        """Determines if a card should be visible based on the search query."""
        if not self._current_filter:
            return True
        
        card = child.get_child()
        if isinstance(card, WallpaperCard):
            return self._current_filter in card.wallpaper.filename.lower()
        return False

    def _on_child_activated(self, flowbox, child: Gtk.FlowBoxChild):
        """Called when a card is clicked/selected."""
        card = child.get_child()
        if isinstance(card, WallpaperCard):
            self._on_card_selected_callback(card.wallpaper)
