import datetime
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Pango

from models.wallpaper import Wallpaper


class PreviewPanel(Gtk.Box):
    """
    Side panel that shows detailed metadata for the selected wallpaper
    and provides action buttons (Apply).
    """

    def __init__(self, apply_callback):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_size_request(300, -1)
        self.add_css_class("preview-panel")
        
        self._apply_callback = apply_callback
        self._current_wallpaper = None

        # Large Preview Image
        self.picture = Gtk.Picture()
        self.picture.set_content_fit(Gtk.ContentFit.CONTAIN)
        self.picture.set_can_shrink(True)
        self.picture.set_vexpand(True)
        self.picture.add_css_class("preview-image")
        
        # Details Box
        self.details_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        
        self.filename_label = Gtk.Label()
        self.filename_label.set_halign(Gtk.Align.START)
        self.filename_label.add_css_class("preview-title")
        self.filename_label.set_wrap(True)
        
        self.res_label = Gtk.Label()
        self.res_label.set_halign(Gtk.Align.START)
        
        self.size_label = Gtk.Label()
        self.size_label.set_halign(Gtk.Align.START)
        
        self.path_label = Gtk.Label()
        self.path_label.set_halign(Gtk.Align.START)
        self.path_label.set_wrap(True)
        self.path_label.set_wrap_mode(Pango.WrapMode.CHAR)
        self.path_label.add_css_class("preview-path")
        
        self.date_label = Gtk.Label()
        self.date_label.set_halign(Gtk.Align.START)
        
        self.details_box.append(self.filename_label)
        self.details_box.append(self.res_label)
        self.details_box.append(self.size_label)
        self.details_box.append(self.path_label)
        self.details_box.append(self.date_label)
        
        # Buttons
        button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        button_box.set_halign(Gtk.Align.END)
        
        self.apply_button = Gtk.Button(label="Apply Wallpaper")
        self.apply_button.add_css_class("suggested-action")
        self.apply_button.connect("clicked", self._on_apply_clicked)
        self.apply_button.set_sensitive(False)
        
        button_box.append(self.apply_button)
        
        self.append(self.picture)
        self.append(self.details_box)
        self.append(button_box)
        
        self._clear_preview()

    def update_preview(self, wallpaper: Wallpaper, thumb_path: str = None):
        """Updates the panel with the selected wallpaper's information."""
        self._current_wallpaper = wallpaper
        
        self.filename_label.set_label(f"<b>{wallpaper.filename}</b>")
        self.filename_label.set_use_markup(True)
        
        self.res_label.set_label(f"Resolution: {wallpaper.resolution_str}")
        self.size_label.set_label(f"Size: {wallpaper.formatted_size}")
        self.path_label.set_label(f"Path: {str(wallpaper.path)}")
        
        mod_time = datetime.datetime.fromtimestamp(wallpaper.last_modified)
        self.date_label.set_label(f"Modified: {mod_time.strftime('%Y-%m-%d %H:%M')}")
        
        # In a real app we might load a slightly larger preview, 
        # but for now we just use the original image file directly.
        # GTK4's Gtk.Picture is efficient enough to scale it down.
        self.picture.set_filename(str(wallpaper.path))
        
        self.apply_button.set_sensitive(True)

    def _clear_preview(self):
        """Resets the preview panel when nothing is selected."""
        self._current_wallpaper = None
        self.filename_label.set_label("No wallpaper selected")
        self.res_label.set_label("")
        self.size_label.set_label("")
        self.path_label.set_label("")
        self.date_label.set_label("")
        self.picture.set_filename(None)
        self.apply_button.set_sensitive(False)

    def _on_apply_clicked(self, button):
        if self._current_wallpaper:
            self._apply_callback(self._current_wallpaper)
