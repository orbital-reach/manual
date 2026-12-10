# Lidar Scanning

The **lidar** is a small spinning laser that fits on the end of the arm in
place of the gripper. It measures how far away things are, all the way
round, in one flat slice, ten times a second. As the arm moves it about,
the station builds a 3D picture of the room out of dots, in the ARM VIEW.

**You need:** the lidar on the arm, and **Lidar** chosen in **TOOL**: see
[Arm Tools](change-the-tool.md). On the arm on the screen, the
scans come from a lidar in the simulation; on the real arm, from the real
one. Nothing else needs setting.

## Scan Display

- **In the ARM VIEW:** the dots the lidar has kept, in rainbow colours by
  how high they are; its newest slice, in green; and its laser beams, as
  red lines.
- **In the cameras window:** press **LIDAR**, beside CAMERAS and
  SIMULATION, for a radar picture of what the lidar sees around it right
  now. It shows once the lidar is running.

**What a scan looks like.** The dots outline whatever the laser has
reached: the enclosure's walls, and the things in the box. A place the
lidar has not yet pointed at stays empty, so the picture fills in as the
arm moves the lidar about. Dots at the same height share a colour, so a
wall shows as bands of colour, from the floor up.

## Starting and Pausing

A scan starts **paused**: the slice and the beams show, but no dots are
kept.

- **Record scan** (the gripper's Close button, under the sticks) starts
  keeping dots. It is lit while it records.
- **Pause scan** (the Open button) stops keeping them. The dots already
  kept stay.

**Dots not staying?** Check that **Record scan** is lit: a paused scan
shows the slice and the beams, and keeps nothing. If the dots stay for a
while and then disappear, **SCAN OPTIONS** is set to remember only the last
sweeps: see [Scan Memory](#scan-memory).

## Scan Modes

The lidar measures well only while it is still, so the station keeps a
scan only once the arm has stopped for half a second. Choose how the arm
stops in **SCAN OPTIONS**, beside TOOL:

| SCAN OPTIONS | Who stops the arm |
|---|---|
| **Manual scan** | You. Move the arm, then let go: each time it stops, the lidar scans. |
| **Semi-auto scan** | The station. Hold a control and the arm moves in short steps, stopping by itself to scan between them. Chosen until another is. |
| **Automatic scan** | The arm, by itself: press **SCAN THE ROOM**. |

### SCAN THE ROOM

With **Automatic scan** chosen, **SCAN THE ROOM** shows beside SCAN
OPTIONS. Press it, and the arm stands up and turns its wrist round,
stopping to scan as it goes. It records while it scans, even if the scan
was paused. Keep hands clear.

!!! warning "Check the lidar's cable first"
    Before SCAN THE ROOM on the real arm, check that the lidar's cable
    leaves room for the wrist to turn a third of a turn each way, and
    watch the arm while it scans, ready to press **STOP**.

- The button reads **STOP SCAN** and how far it has got, for example
  **STOP SCAN 40%**. Press it to stop the scan.
- The mode list in CONTROLS says **Scanning the room**.
- **STOP** holds the arm still at once, as always.
- Before the arm moves, the station checks every stop of the scan. If
  any of them would meet the invisible walls, the scan does not start,
  rather than stopping halfway.

## Scan Memory

Also in **SCAN OPTIONS**:

- **Remember every sweep** (chosen until another is): every dot stays
  until you clear the scan.
- **Remember only the last 10, 50 or 200 sweeps**: the station forgets as
  it goes, so the dots show what is there now. A sweep is one turn of the
  lidar, a tenth of a second, while the arm is still. Fewer sweeps forget
  faster.

**Clear scan**, at the bottom of SCAN OPTIONS, forgets every dot and starts
a new scan.

The station remembers which way to scan and how much to remember, even
after a restart. Changing TOOL away from the lidar clears its dots from
the ARM VIEW.
