#!/usr/bin/env python3
import sys

# Ensure GTK modules can be imported
import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Gio', '2.0')

from app import WallpaperManagerApp


def main():
    """
    Entry point for the Wallpaper Manager application.
    Instantiates the Application and starts the GTK main loop.
    """
    app = WallpaperManagerApp()
    exit_status = app.run(sys.argv)
    sys.exit(exit_status)


if __name__ == "__main__":
    main()
