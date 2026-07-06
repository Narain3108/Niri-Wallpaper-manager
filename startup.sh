#!/usr/bin/env bash

# NiriTools Wallpaper Startup Script
# Add this to your Niri configuration to run on startup:
# spawn-at-startup "/home/butcher/Desktop/NiriTools/wallpaper_manager/startup.sh"

CONFIG_FILE="$HOME/.config/niri-tools/config.json"

if [ -f "$CONFIG_FILE" ]; then
    # Extract the current wallpaper path using jq or python
    # We use python3 since we know it's available
    WALLPAPER=$(python3 -c "import json; print(json.load(open('$CONFIG_FILE')).get('current_wallpaper', ''))" 2>/dev/null)
    
    if [ -n "$WALLPAPER" ] && [ -f "$WALLPAPER" ]; then
        killall swaybg 2>/dev/null
        swaybg -i "$WALLPAPER" -m fill &
    else
        echo "No valid wallpaper found in config."
    fi
else
    echo "Config file not found."
fi
