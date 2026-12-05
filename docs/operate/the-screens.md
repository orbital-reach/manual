# Screen Layout

The station computer, on the students' desk, has two monitors. While the
station program is open, each monitor shows one of its two windows:

- the **main window**, where students choose missions and move the arm;
- the **cameras window**, with the pictures from the cameras in the
  enclosure, or from inside the simulation.

This page names every part of both windows, so that when another page
says, for example, "open ARM POSES and press GO HOME", you know where
to look. To open the station, see [Daily Startup](start-the-day.md).

!!! check "To check"
    - [ ] Which monitor shows which window at the student desk
    - [ ] Replace the drawings below with photos of the real screens, with
          the arm and the camera pictures showing

## Main Window { #the-main-window }

![The main window, with its five parts numbered](images/ops-window.png){ .framed }

1. **ARM VIEW**: a 3D picture of the arm, which moves as the arm moves.
   Its buttons are described [below](#the-arm-views-buttons).
2. **The mission area**. It starts on **WELCOME**; **CHOOSE A MISSION**
   opens the list. See [Running Missions](run-a-mission.md).
3. **SHUT DOWN** ends the day. It asks for the [PIN](the-pin.md). See
   [Daily Shutdown](end-the-day.md).
4. **CONTROLS**: the on-screen controls that move the arm. See
   [Arm Controls](control-the-arm.md).
5. **MISSION LOG**: what the station is doing, and anything that is wrong.
   Click any message to see what it means. See
   [MISSION LOG Messages](../fix/messages.md).

When the station opens, only the mission area is out:

- **ARM VIEW** is tucked away at the left edge. **CHOOSE A MISSION**
  brings it out, and so does clicking the narrow strip at the left edge.
- **CONTROLS** is folded to one line. Press **▲** at its right end to open
  it, and **▼** to fold it again. Folding it lets go of every control, so
  the arm stops.

### ARM VIEW Buttons { #the-arm-views-buttons }

![TOOL, ARM POSES and SWITCH TO REAL ARM](images/arm-view-buttons.png){ .framed }

**TOOL**
:   What is on the end of the arm. Change it only when you have fitted
    that tool. It asks for the PIN. See
    [Arm Tools](change-the-tool.md).

**SCAN OPTIONS** and **SCAN THE ROOM**
:   Only while the lidar is the tool: how it scans, and a button for the
    arm to scan by itself. See
    [Lidar Scanning](scan-with-the-lidar.md).

**ARM POSES**
:   A menu: **GO HOME** sends the arm to its home position, and
    **GO TO REST POSE** sends it home and then down to rest. The
    **SET** items are for grown-ups: they change where home and rest are,
    and ask for the PIN. See
    [Home and Rest Positions](change-the-tool.md#home-and-rest-for-each-tool).

**SWITCH TO REAL ARM** / **SWITCH TO SIMULATION**
:   Which arm the controls move: the real one, or the one in the
    simulation on the screen. See
    [Real Arm and Simulation](real-arm-and-screen-arm.md).

## Cameras Window { #the-cameras-window }

![The cameras window, with its parts numbered](images/cameras-window.png){ .framed }

1. **RESTART CAMERAS** switches the camera computer off and on again, if
   pictures stop. When that computer is off, the button says
   **TURN CAMERAS ON**. See
   [No Camera Picture](../fix/no-camera-picture.md).
2. **CAMERAS** / **SIMULATION**: the real cameras, or views from inside
   the simulation. The window follows the arm being controlled: SIMULATION
   for the arm on the screen, CAMERAS for the real arm.
3. **CAMERAS AT ONCE**: how many pictures the big grid shows (2, 4 or 6).
4. Each picture's name, and what it is doing:

    | It says | Meaning |
    |---|---|
    | *(a picture)* | the camera is working |
    | **STANDBY** | no picture is coming from this camera |
    | **WAITING** | the camera is on, but its picture has paused; it comes back by itself |
    | **CAMERA FEED OFF** | the camera feed is switched off: switch 3, **CAMERA**, on the control panel, or **3 CAMERA FEED** under Startup switches on the screen |

5. **⇅** turns that picture upside down; press it again to undo.
   **⤢** makes that picture the only one in the big grid; **⇲** shows
   them all again.
6. The strip of small pictures: every other view, including drawn ones
   like the radar of objects the cameras have seen. Drag a small picture
   into the big grid to swap it in.
7. **PATH** opens the waypoints for [Assisted mode](control-the-arm.md#assisted-mode).

When a camera sees a [tagged object](../reproduce/print-a-tag.md), its name
says **TAP TO SCAN**: tap the object in the picture to open its card.
