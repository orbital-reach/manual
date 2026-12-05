#!/bin/bash
# Build the manual's offline copy on this computer, and put a Manual icon on
# its desktop and in its menu. Run it again after `git pull` to refresh the
# copy; the icon stays as it is.
#
#   scripts/install-offline.sh            # build, and install the icon
#   scripts/install-offline.sh --build    # build only
#
# Needs internet the first time only, to install the build tool.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SITE="$ROOT/site"
VERSION=0.1.2      # the version .github/workflows/docs.yml builds the website with

die() { echo "install-offline: $*" >&2; exit 1; }

# Firefox on Ubuntu is a snap, and a snap cannot open files inside a hidden
# folder (one whose name starts with a dot). Tested 2026-11-18: the same page
# rendered from ~/arm_manual/site and produced nothing from ~/.something.
case "$SITE" in
  */.*) die "$SITE is inside a hidden folder, which Firefox cannot open. Move the manual's folder somewhere else, for example ~/arm_manual." ;;
esac

# 1. The build tool, once, in its own folder (.venv), at the website's version.
if [ ! -x "$ROOT/.venv/bin/zensical" ]; then
  # A fresh Ubuntu has no venv module (its package is python3-venv), and
  # python3 -m venv then stops half-way, with a message about ensurepip.
  python3 -c 'import ensurepip' 2>/dev/null || die "this computer needs one more package first. Paste this line, press Enter, then type this computer's password and press Enter (nothing shows while you type the password):

  sudo apt install -y python3-venv

Then run this again."
  echo "installing the build tool (needs internet)..."
  # PYTHONPATH cleared here too: in a ROS terminal pip otherwise prints a
  # red "ERROR: pip's dependency resolver ..." about ROS's own packages,
  # harmless, and alarming to whoever is following the manual.
  env -u PYTHONPATH python3 -m venv "$ROOT/.venv"
  env -u PYTHONPATH "$ROOT/.venv/bin/pip" install --timeout 120 --retries 5 "zensical==$VERSION"
fi

# 2. The offline copy. PYTHONPATH is cleared because a ROS shell sets one,
# and it leaks into the build tool's Python.
cd "$ROOT"
env -u PYTHONPATH "$ROOT/.venv/bin/zensical" build --clean
[ -f "$SITE/index.html" ] || die "the build did not write $SITE/index.html"
echo "built $SITE"

[ "${1:-}" = "--build" ] && exit 0

# 3. The icon: in the menu, and on the desktop.
APPS="$HOME/.local/share/applications"
mkdir -p "$APPS"
LAUNCHER="$APPS/arm-manual.desktop"
cat > "$LAUNCHER" <<EOF
[Desktop Entry]
Type=Application
Name=Manual
Comment=The Orbital Reach teachers' manual, the copy on this computer
Exec=xdg-open $SITE/index.html
Icon=$ROOT/docs/assets/logo.png
Terminal=false
Categories=Education;
EOF
chmod +x "$LAUNCHER"
echo "installed $LAUNCHER"

DESKTOP="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
if [ -d "$DESKTOP" ]; then
  ICON="$DESKTOP/arm-manual.desktop"
  cp "$LAUNCHER" "$ICON"
  chmod +x "$ICON"
  # GNOME will not run a desktop icon it does not trust, and only gio can
  # mark it. From VS Code's terminal gio fails unless run with a clean
  # environment (arm_ws docs/station-gui-testing.md, "Lessons from POWER
  # SWITCHES"), hence env -i.
  # gio can answer success and store nothing (seen 2026-11-18 for a file
  # under /tmp), so the flag is read back before saying it is set.
  clean_gio() {
    env -i HOME="$HOME" XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-}" \
      DBUS_SESSION_BUS_ADDRESS="${DBUS_SESSION_BUS_ADDRESS:-}" /usr/bin/gio "$@"
  }
  clean_gio set "$ICON" metadata::trusted true 2>/dev/null || true
  if clean_gio info -a metadata::trusted "$ICON" 2>/dev/null \
       | grep -q 'metadata::trusted: true'; then
    echo "installed $ICON (trusted)"
  else
    echo "installed $ICON (could not mark it trusted: right-click it and choose Allow Launching)"
  fi
else
  echo "no desktop folder at $DESKTOP: the icon is in the menu only"
fi
