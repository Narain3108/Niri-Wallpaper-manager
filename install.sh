#!/usr/bin/env bash

echo "Deploying NiriTools Wallpaper Manager to local system..."

# 1. Ensure local bin and applications directories exist
mkdir -p ~/.local/bin
mkdir -p ~/.local/share/applications

# 2. Make the main script executable
chmod +x /home/butcher/Desktop/NiriTools/wallpaper_manager/main.py

# 3. Create a symlink in ~/.local/bin so it can be run from anywhere
ln -sf /home/butcher/Desktop/NiriTools/wallpaper_manager/main.py ~/.local/bin/niri-wallpaper-manager

# 4. Copy the .desktop file to the applications folder for app launchers
cp /home/butcher/Desktop/NiriTools/wallpaper_manager/com.niritools.WallpaperManager.desktop ~/.local/share/applications/

# 5. Make startup script executable
chmod +x /home/butcher/Desktop/NiriTools/wallpaper_manager/startup.sh

echo "Deployment complete! You can now launch it from your app launcher as 'Wallpaper Manager' or from the terminal using 'niri-wallpaper-manager'."
echo "To ensure it starts with Niri, add this to your Niri config:"
echo "spawn-at-startup \"/home/butcher/Desktop/NiriTools/wallpaper_manager/startup.sh\""
