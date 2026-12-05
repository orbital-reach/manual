# What's on the two monitors

The station computer, on the students' desk, has two monitors. While the
station program is open, each monitor shows one of its two windows:

- the **main window**, where students choose missions and move the arm;
- the **cameras window**, with the pictures from the cameras in the
  enclosure, or from inside the simulation.

This page names every part of both windows, so that when another page
says, for example, "open ARM POSES and press GO HOME", you know where
to look. To open the station, see [Start the day](start-the-day.md).

!!! check "To check"
    - [ ] Which monitor shows which window in the trailer
    - [ ] Replace the drawings below with photos of the real screens, with
          the arm and the camera pictures showing

## The main window: missions, arm and controls { #the-main-window }

![The main window, with its five parts numbered](images/ops-window.png){ .framed }

1. **ARM VIEW**: a 3D picture of the arm, which moves as the arm moves.
   Its buttons are described [below](#the-arm-views-buttons).
2. **The mission area**. It starts on **WELCOME**; **CHOOSE A MISSION**
   opens the list. See [Run a mission](run-a-mission.md).
3. **SHUT DOWN** ends the day. It asks for the [PIN](the-pin.md). See
   [End the day](end-the-day.md).
4. **CONTROLS**: the on-screen controls that move the arm. See
   [Move the arm](control-the-arm.md).
5. **MISSION LOG**: what the station is doing, and anything that is wrong.
   Click any message to see what it means. See
   [What the MISSION LOG says](../fix/messages.md).

When the station opens, only the mission area is out:

- **ARM VIEW** is tucked away at the left edge. **CHOOSE A MISSION**
  brings it out, and so does clicking the narrow strip at the left edge.
- **CONTROLS** is folded to one line. Press **▲** at its right end to open
  it, and **▼** to fold it again. Folding it lets go of every control, so
  the arm stops.

### The ARM VIEW's buttons

![TOOL, ARM POSES and SWITCH TO REAL ARM](images/arm-view-buttons.png){ .framed }

**TOOL**
:   What is on the end of the arm. Change it only when you have fitted
    that tool. It asks for the PIN. See
    [Change the tool](change-the-tool.md).

**SCAN OPTIONS** and **SCAN THE ROOM**
:   Only while the lidar is the tool: how it scans, and a button for the
    arm to scan by itself. See
    [Scan the room with the lidar](scan-with-the-lidar.md).

**ARM POSES**
:   A menu: **GO HOME** sends the arm to its home position, and
    **GO TO REST POSE** sends it home and then down to rest. The
    **SET** items are for grown-ups: they change where home and rest are,
    and ask for the PIN. See
    [Home and rest, for each tool](change-the-tool.md#home-and-rest-for-each-tool).

**SWITCH TO REAL ARM** / **SWITCH TO SIMULATION**
:   Which arm the controls move: the real one, or the one in the
    simulation on the screen. See
    [The real arm and the arm on the screen](real-arm-and-screen-arm.md).

## The cameras window: the camera pictures { #the-cameras-window }

![The cameras window, with its parts numbered](images/cameras-window.png){ .framed }

1. **RESTART CAMERAS** switches the camera computer off and on again, if
   pictures stop. When that computer is off, the button says
   **TURN CAMERAS ON**. See
   [A camera shows no picture](../fix/no-camera-picture.md).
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
    | **CAMERA FEED OFF** | the camera feed is switched off on the control panel's startup switches |

5. **⇅** turns that picture upside down; press it again to undo.
   **⤢** makes that picture the only one in the big grid; **⇲** shows
   them all again.
6. The strip of small pictures: every other view, including drawn ones
   like the radar of objects the cameras have seen. Drag a small picture
   into the big grid to swap it in.
7. **PATH** opens the waypoints for [Assisted mode](control-the-arm.md#assisted-mode).

When a camera sees a [tagged object](../reproduce/print-a-tag.md), its name
says **TAP TO SCAN**: tap the object in the picture to open its card.
