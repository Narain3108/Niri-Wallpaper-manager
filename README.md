# NiriTools: Wallpaper Manager

A lightning-fast, ultra-compact wallpaper switcher designed specifically for Wayland and the Niri Window Manager.

## Features
- **Compact UI**: Spawns as a centered, unobtrusive utility widget instead of a bulky application.
- **Instant Apply**: Click any wallpaper to instantly apply it to your desktop and close the widget.
- **Asynchronous Loading**: Thumbnails are generated dynamically using background threads to ensure the UI remains buttery smooth.
- **Wayland Native**: Uses `swaybg` to manage wallpapers cleanly under Wayland compositors.

## Prerequisites
- Python 3.12+
- `swaybg` (Required to actually set the wallpaper)
- `python3-gi` (PyGObject for GTK4)
- `python3-pil` (Pillow for thumbnail generation)

## Installation & Deployment
To install the tool natively into your Linux system so it behaves like a standard application (accessible via app launchers like wofi or fuzzel):

1. Clone or download this repository.
2. Ensure you have your wallpapers stored in `~/Pictures/wallpapers` (or update `constants.py`).
3. Run the deployment script:
   ```bash
   chmod +x install.sh
   ./install.sh
   ```

## Niri Integration
To make sure your selected wallpaper persists across reboots, add the startup script to your `~/.config/niri/config.kdl`:
```kdl
spawn-at-startup "/bin/bash" "~/.local/bin/niri-wallpaper-manager-startup"
```
*(Note: Be sure to use the absolute path to `startup.sh` if the above alias is not set).*

## Usage
Simply launch **Wallpaper Manager** from your application menu, or run `niri-wallpaper-manager` from the terminal. The utility will spawn in the center of your screen. Click an image to apply!
