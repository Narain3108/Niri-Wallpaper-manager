import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gdk, GLib, Pango,Gio

from models.wallpaper import Wallpaper


class WallpaperCard(Gtk.Box):
    """
    Represents a single wallpaper item in the grid.
    Displays the thumbnail, filename, and resolution.
    """

    def __init__(self, wallpaper: Wallpaper, thumbnail_service):
        super().__init__()
        self.add_css_class("wallpaper-card")
        self.set_margin_top(8)
        self.set_margin_bottom(8)
        self.set_margin_start(8)
        self.set_margin_end(8)
        
        self.wallpaper = wallpaper
        self._thumbnail_service = thumbnail_service
        
        self.overlay = Gtk.Overlay()
        
        # Image Widget
        self.picture = Gtk.Picture()
        self.picture.set_size_request(160, 120)
        self.picture.set_can_shrink(True)
        self.picture.set_content_fit(Gtk.ContentFit.CONTAIN)
        self.picture.add_css_class("wallpaper-thumbnail")
        
        self.overlay.set_child(self.picture)
        
        # Text Overlay Box (Background)
        self.text_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        self.text_box.set_valign(Gtk.Align.END)
        self.text_box.add_css_class("wallpaper-text-overlay")
        
        self.filename_label = Gtk.Label(label=wallpaper.filename)
        self.filename_label.set_ellipsize(Pango.EllipsizeMode.END)
        self.filename_label.set_halign(Gtk.Align.CENTER)
        self.filename_label.set_hexpand(True)
        self.filename_label.add_css_class("wallpaper-filename")
        
        self.text_box.append(self.filename_label)
        self.overlay.add_overlay(self.text_box)
        
        self.append(self.overlay)
        
        # Request Thumbnail
        self._load_thumbnail()

    def _load_thumbnail(self):
        """Asynchronously loads the thumbnail from the service."""
        # Using a target size of 320x240 for high-DPI scaling of a 160x120 widget
        self._thumbnail_service.generate_thumbnail_async(
            image_path=self.wallpaper.path,
            target_size=(320, 240),
            callback=self._on_thumbnail_ready
        )

    def _on_thumbnail_ready(self, thumb_path):
        """Callback when thumbnail is generated and saved to cache."""
        if thumb_path and thumb_path.exists():
            file = Gio.File.new_for_path(str(thumb_path))
            # Fallback to standard Gtk.Picture methods
            self.picture.set_filename(str(thumb_path))
        else:
            # Could set a placeholder image here
            pass
