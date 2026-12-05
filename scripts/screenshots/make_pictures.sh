#!/usr/bin/env bash
# The manual's marked-up pictures of the station's own windows, made again.
#
#     ~/arm_manual/scripts/screenshots/make_pictures.sh
#
# Needs ~/arm_ws, built, on this computer. Nothing appears on the screen,
# and the station's own missions and settings are neither read nor changed
# (capture_station.py works in a scratch home). The pictures are written
# into docs/ over the old ones: look at them, then commit.
#
#     ~/arm_manual/scripts/screenshots/make_pictures.sh --turbowarp <folder>
#
# also makes the Block Coding page's TurboWarp pictures, with TurboWarp
# Desktop from <folder> (its Linux .tar.gz, unpacked). Read the top of
# capture_turbowarp.py first: on a computer with the station, do not start
# or close the station while it runs, about a minute.
#
# What each picture rings and says: make_pictures.py.

set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
TURBOWARP=""
if [ "$1" = "--turbowarp" ]; then
  TURBOWARP="$(cd "$2" && pwd)"
fi
RAW="$(mktemp -d -t manual-captures-XXXXXX)"
ROS="source /opt/ros/jazzy/setup.bash && source $HOME/arm_ws/install/setup.bash"
CLEAN=(env -i HOME="$HOME" PATH=/usr/bin:/bin LANG=C.UTF-8 PYTHONDONTWRITEBYTECODE=1)

"${CLEAN[@]}" bash -c "$ROS && python3 '$HERE/capture_station.py' '$RAW'"
if [ -n "$TURBOWARP" ]; then
  "${CLEAN[@]}" unshare -rn bash -c "$ROS && python3 '$HERE/capture_turbowarp.py' '$TURBOWARP' '$RAW'"
fi
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/make_pictures.py" "$RAW"
echo "Done. The pictures are in docs/; the unmarked captures in $RAW"
