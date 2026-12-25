#!/bin/sh
# Puts Manta in this user's own folders, with its menu entry and icon. No administrator rights needed.
#     ./INSTALL.sh            install for me
#     ./INSTALL.sh --remove   take it out again
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
APPS="$HOME/.local/share/applications"
ICONS="$HOME/.local/share/icons/hicolor/256x256/apps"
DEST="$HOME/.local/lib/manta"
BIN="$HOME/.local/bin"

if [ "$1" = "--remove" ]; then
    rm -rf "$DEST" "$BIN/manta" "$APPS/manta.desktop" "$ICONS/manta.png"
    command -v update-desktop-database >/dev/null && update-desktop-database "$APPS" || true
    echo "Manta has been removed. Your own files and projects were not touched."
    exit 0
fi

mkdir -p "$DEST" "$APPS" "$ICONS" "$BIN"
cp -r "$HERE/." "$DEST/"
ln -sf "$DEST/Manta" "$BIN/manta"
cp "$HERE/manta.png" "$ICONS/manta.png"
sed "s|^Exec=manta|Exec=$DEST/Manta|" "$HERE/manta.desktop" > "$APPS/manta.desktop"
command -v update-desktop-database >/dev/null && update-desktop-database "$APPS" || true

echo "Manta is installed."
echo "  Start it from the menu, or type manta in a terminal."
case ":$PATH:" in
    *":$BIN:"*) ;;
    *) echo "  ($BIN is not in your PATH, so the command only works once you add it.)" ;;
esac
