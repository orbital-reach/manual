# Control Panel { .no-section-numbers }

Every switch, button, stick, knob, slider, light and display on the
control panel, and what it does. Each part's name is printed on the
panel, and this page uses those names. Where the station's screen calls
the same thing something else, the screen's name is in brackets. In the
picture each part also has a number or a letter: look it up in the
[index](#index) below.

![The control panel's top, each part with its number or letter](images/control-panel-labelled.jpg){ .framed }

!!! check "To check: draft written by Claude from the station's code"
    Taken from the station's software, the panel's notes in the
    project's `docs/control-panel.md`, and a picture of the panel's top
    (2026-12-05). Before teachers use this page:

    - [ ] **The numbers and letters in the picture are this manual's**,
          not printed on the panel. Switches 1-6, buttons 7-14 and lights
          A-J follow the panel builders' numbering; 15-25 and K-M were
          added for this page.
    - [ ] **The knobs' small words are not confirmed.** They were read
          from a small picture: **LOOK DOWN**, **FREE** and **LOOK
          FORWARD** on ARM POSITION (17), and **DIRECT**, **HAND** and
          **ASSEMBLY** on CONTROL MODE (18). Read them off the panel.
    - [ ] **Which job BIG MOVE (20) and SMALL MOVE (21) do is not
          decided.** This page gives BIG MOVE, the middle stick of FLIGHT,
          the screen's Local move, and SMALL MOVE, the right-hand one, its
          Global move, as the station was set up on 2026-12-05.
    - [ ] Where the **master switch** sits: it is not in the picture.
    - [ ] Try every control in each mode, and correct anything described
          wrongly. Assisted mode has not yet been tried from the panel.
    - [ ] **The displays (K, L, M)** have not yet been seen working.

## Panel Basics

- **Switch 6, INPUT, decides what the panel drives.** INPUT **on**: the
  panel flies the arm. INPUT **off**: SCREEN MODE, where the arm is
  frozen and the sticks work the screen instead. See
  [SCREEN MODE](#screen-mode).
- **The sticks are all or nothing.** Each push is full speed, however
  gently it is pushed. Near anything, slide the SPEED slider (24) to
  **SLOW**.
- **Most buttons light up while they are held** and doing something. A
  button that stays dark when pressed is not doing anything in that mode.
- **A few printed words are used twice.** LIGHTS is switch 4 and slider
  25; CAMERA is switch 3 and light B; SPEED is slider 24 and display M;
  TURN LEFT and TURN RIGHT are buttons 15 and 16, and two sides of the
  TILT/TURN stick (22). The number tells them apart.

## HELP Button { #help-freeze }

**14, the big red HELP button**, at the top right, on its own. Press it
and the arm freezes where it is. Press it **again** to let the arm move.
It is the same as **STOP** on the screen and **B** on the game
controller, and it works in every mode, SCREEN MODE included, even when
the screen has taken charge of the panel.

Its own light stays on while the arm is frozen by it. Light E (HELP, in
STATUS & MODE) is on whenever the arm is frozen, by anything.

## Panel Layout

Coloured outlines split the panel into five regions, each with its name
printed at its top left. Switch 1 (OFF / ON) is at the top left, above
SYSTEMS, and HELP (14) at the top right, outside the regions.

| Region | Outline | Where | Holds |
|---|---|---|---|
| [SYSTEMS](#systems) | orange | left | switches 2-6, each with its light F-J beside it |
| [STATUS & MODE](#status-mode) | purple | top | lights A-E, and the ARM POSITION (17) and CONTROL MODE (18) knobs |
| [FLIGHT](#flight) | yellow | bottom | ROTATE (19), OPEN GRIPPER and CLOSE GRIPPER (7, 8), the BIG MOVE and SMALL MOVE sticks (20, 21), FORWARD and BACK (9, 10) |
| [ARM](#arm) | blue-purple | right | TURN LEFT and TURN RIGHT (15, 16), and the TILT/TURN stick (22) |
| [MISSION](#mission) | light blue | centre | the displays K-M, the sliders 23-25, and SWITCH JOINT, GO REST and GO HOME (11-13) |

## Part Index { #index }

| | Printed name | What it is | Region |
|---|---|---|---|
| 1 | OFF / ON | switch 1, the power switch | [Power](#power) |
| 2 | MONITORS | switch 2: the station program and its screens | [SYSTEMS](#systems) |
| 3 | CAMERA | switch 3: the camera pictures (CAMERA FEED) | [SYSTEMS](#systems) |
| 4 | LIGHTS | switch 4: the room's lights | [SYSTEMS](#systems) |
| 5 | CONTROL ARM | switch 5: the real arm, or the arm on the screen (REAL ARM) | [SYSTEMS](#systems) |
| 6 | INPUT | switch 6: the panel flies the arm, or works the screen | [SYSTEMS](#systems) |
| 7 | OPEN GRIPPER | button | [FLIGHT](#flight) |
| 8 | CLOSE GRIPPER | button | [FLIGHT](#flight) |
| 9 | FORWARD | button | [FLIGHT](#flight) |
| 10 | BACK | button | [FLIGHT](#flight) |
| 11 | GO HOME | button | [MISSION](#mission) |
| 12 | GO REST | button | [MISSION](#mission) |
| 13 | SWITCH JOINT | button | [MISSION](#mission) |
| 14 | HELP | the big red button | [HELP](#help-freeze) |
| 15 | TURN LEFT | button | [ARM](#arm) |
| 16 | TURN RIGHT | button | [ARM](#arm) |
| 17 | ARM POSITION | 3-way knob | [STATUS & MODE](#status-mode) |
| 18 | CONTROL MODE | 3-way knob | [STATUS & MODE](#status-mode) |
| 19 | ROTATE | turning knob | [FLIGHT](#flight) |
| 20 | BIG MOVE | stick | [FLIGHT](#flight) |
| 21 | SMALL MOVE | stick | [FLIGHT](#flight) |
| 22 | TILT/TURN | stick | [ARM](#arm) |
| 23 | AUDIO | slider: the sound (Volume) | [MISSION](#mission) |
| 24 | SPEED | slider: the arm's speed (Speed) | [MISSION](#mission) |
| 25 | LIGHTS | slider: the flashlight on the arm (Flashlight) | [MISSION](#mission) |
| A | COMPUTER | light: the station computer (STATION COMPUTER) | [STATUS & MODE](#status-mode) |
| B | CAMERA | light: the camera computer (CAMERA COMPUTER) | [STATUS & MODE](#status-mode) |
| C | ARM | light: the arm | [STATUS & MODE](#status-mode) |
| D | ENCLOSURE | light: the door (DOOR) | [STATUS & MODE](#status-mode) |
| E | HELP | light: the arm is frozen (FROZEN) | [STATUS & MODE](#status-mode) |
| F-J | none | the lights beside switches 2-6 | [SYSTEMS](#systems) |
| K | CURRENT TIME | display | [MISSION](#mission) |
| L | PERIOD IN MISSION | display: the mission's time | [MISSION](#mission) |
| M | SPEED | display: the gripper's speed | [MISSION](#mission) |

## Power and Master Switches { #power }

**Switch 1**, printed **OFF / ON**, at the top left of the panel.

- **On:** wakes the station computer. The screens come on and show a
  loading screen that says **STANDBY**: the station computer is up, and
  waiting for switch 2.
- **Off:** closes the station program if it is open, turns the screens
  off, and powers the station computer down. Light A blinks while it
  goes. The panel goes dark last.

**The master switch**, on the side of the panel, powers the panel itself.
Turn switch 1 off first, wait for the panel to go dark, and only then
turn the master switch off.

!!! warning "Rest the real arm before switching off"
    Turning switch 1 or switch 2 (MONITORS) off switches the real arm off
    where it is, and a standing arm may fall. If the arm is not resting,
    the screen asks first, with **THE ARM IS STILL STANDING**: turn the
    switch back on, press **GO REST** (12), wait for the arm to settle,
    then turn the switch off again.

## SYSTEMS Region: Startup Switches { #systems }

Orange outline, printed **SYSTEMS**, left side of the panel. Each switch
has its light beside it: F beside 2, G beside 3, H beside 4, I beside 5,
J beside 6.

Lights F-I all work the same way: **off** with the switch off,
**blinking** while what it switched on gets ready, **steady** once ready.

| Switch | On | Off | Its light is steady once |
|---|---|---|---|
| **2, MONITORS** | opens the station program: the loading screen says **PLEASE WAIT**, then the two station windows open | runs **SHUT DOWN**: the real arm, the camera computer and the room's lights switch off, the program closes, and the loading screen comes back | **F**: the station is ready |
| **3, CAMERA** | shows the cameras | every camera picture says **CAMERA FEED OFF**. The cameras keep running | **G**: a real camera's picture is on the screen |
| **4, LIGHTS** | the room's lights show what the station or the mission asks for | the room's lights go dark | **H**: the lights' controller answers |
| **5, CONTROL ARM** | flies the real arm, and the cameras window shows the real cameras. If the real arm is off, switches it on first: **about two minutes, then it moves home by itself** | flies the arm on the screen instead, and the cameras window shows the simulation's views. The real arm stays where it is | **I**: the real arm is connected |
| **6, INPUT** | the panel flies the arm | **SCREEN MODE**: the arm freezes, and the panel works the screen | **J** is on in SCREEN MODE (INPUT off) |

Switch 2 off asks first if the real arm is standing: see
[Power](#power). Switch 5 acts once each time it is flipped: if the arm
is switched to the other one on the screen afterwards, the switch does
not follow. The screen has its own switches 3, 4 and 5, under **Startup
switches** in the CONTROLS mode list, and they follow the panel's. There
they are named **3 CAMERA FEED**, **4 LIGHTS** and **5 REAL ARM**.

!!! note "THE SCREEN IS IN CHARGE"
    Under **Startup switches** on the screen there is a box, **THE SCREEN
    IS IN CHARGE**, behind the PIN. When it is ticked, the station
    ignores the panel's switches 3-6, sticks and buttons: only switches 1
    and 2, and HELP, still work. If the whole panel seems dead, check
    this box first.

## STATUS & MODE Region { #status-mode }

Purple outline, printed **STATUS & MODE**, top of the panel.

### Lights A-E

The screen shows these five lights too, under **Startup switches**, by
the names in brackets.

| | Light | Off | Blinking | Steady |
|---|---|---|---|---|
| A | **COMPUTER** (STATION COMPUTER) | off | starting up, or shutting down after switch 1 goes off | up and running |
| B | **CAMERA** (CAMERA COMPUTER) | off | slowly: starting up or shutting down | up |
| C | **ARM** | the arm's computer is off | slowly: switching on and connecting. **Fast: the real arm is pushing against something** | ready to fly |
| D | **ENCLOSURE** (DOOR) | the door is shut | slowly: open, with the arm off. **Fast: open, with the arm on**, which stays still until the door is shut | |
| E | **HELP** (FROZEN) | the arm can move | | the arm is frozen: by HELP, by STOP on the screen, or by SCREEN MODE |

No light on the panel flashes three times a second or faster.

### ARM POSITION Knob (17)

The left 3-way knob. In **Manual mode**, where the gripper points while
it moves. The screen's **Head mode** buttons do the same, by the names in
brackets.

| Left | Middle | Right |
|---|---|---|
| **LOOK DOWN** (Downward): the gripper keeps pointing at the floor | **FREE** (Free): the gripper can point anywhere | **LOOK FORWARD** (Horizontal): the gripper stays level |

### CONTROL MODE Knob (18)

The right 3-way knob. The screen's mode list names the modes in brackets.

| Left | Middle | Right |
|---|---|---|
| **DIRECT** (Single joint mode): one joint at a time | **HAND** (Manual mode): the usual mode | **ASSEMBLY** (Assisted mode): the arm follows a mission's path |

The modes are described in [Arm Controls](control-the-arm.md#choose-a-mode).

Both knobs light up while the panel is flying the arm (INPUT on).

!!! note "The knobs act only when turned"
    A knob sends its choice when it is turned, not all the time. If the
    mode or the head mode is changed on the screen, the knob does not
    follow, and leaving Manual mode sets the head mode back to Free. To
    make the knob count again, turn it away and back.

## FLIGHT Region { #flight }

Yellow outline, printed **FLIGHT**, along the bottom of the panel. Left
to right:

| | Control | Manual mode | Single joint mode | Assisted mode | SCREEN MODE |
|---|---|---|---|---|---|
| 19 | **ROTATE** knob | spins the gripper round where it points, a little each click | nothing | nothing | nothing |
| 7 | **OPEN GRIPPER** | opens the gripper a little at a time, while held | the same | the same | presses the button the ring is on |
| 8 | **CLOSE GRIPPER** | closes the gripper a little at a time, while held | the same | the same | back, or shuts a box |
| 20 | **BIG MOVE** stick | **Local move**: FORWARD and BACK move the gripper up and down, LEFT and RIGHT move it left and right | FORWARD and BACK move the chosen joint | Local move | scroll |
| 9 | **FORWARD** | the gripper towards what it points at, while held | nothing | along the path, then straight forward | nothing |
| 10 | **BACK** | the gripper away from what it points at, while held | nothing | back along the path | nothing |
| 21 | **SMALL MOVE** stick | **Global move**: LEFT and RIGHT turn the whole arm on its base, FORWARD and BACK tip the wrist | FORWARD and BACK move the chosen joint | nothing | moves the pointer |

**With the magnet or the lidar on the arm**, OPEN GRIPPER and CLOSE
GRIPPER do what the screen's two buttons do then: CLOSE GRIPPER is
**Magnet on** and OPEN GRIPPER **Magnet off**; with the lidar, CLOSE
GRIPPER is **Record scan** and OPEN GRIPPER **Pause scan**. See
[Arm Tools](change-the-tool.md).

!!! note "FORWARD and BACK on the sticks"
    The FORWARD and BACK printed on the BIG MOVE and SMALL MOVE sticks
    are only their up and down: neither stick moves the gripper forward
    or back. To push the gripper forward or pull it back, use the
    FORWARD and BACK buttons (9, 10).

On the screen, these are the **Local move** stick (BIG MOVE), the
**Global move** stick (SMALL MOVE), the **Forward and back** slider
(FORWARD and BACK) and the **Spin** slider (ROTATE): see
[Arm Controls](control-the-arm.md#manual-mode).

## ARM Region { #arm }

Blue-purple outline, printed **ARM**, right side of the panel.

| | Control | Manual mode | Single joint mode | Assisted mode | SCREEN MODE |
|---|---|---|---|---|---|
| 15 | **TURN LEFT** button | swing the wrist left, while held | the previous joint | the previous waypoint | nothing |
| 16 | **TURN RIGHT** button | swing the wrist right, while held | the next joint | the next waypoint | nothing |
| 22 | **TILT/TURN** stick | the gripper's aim: TILT UP and TILT DOWN tilt it, TURN LEFT and TURN RIGHT turn it | TILT UP and TILT DOWN move the chosen joint | nothing | jump to the next button that way |

The buttons and the stick both say TURN LEFT and TURN RIGHT, and do
different things: the buttons swing the wrist (the screen's **Swing**
slider), and the stick turns where the gripper points (the screen's
**Tilt and turn** stick).

## MISSION Region { #mission }

Light blue outline, printed **MISSION**, centre of the panel: the
displays on the left, the sliders in the middle, the buttons on the
right.

### Displays K-M

| | Display | Shows |
|---|---|---|
| K | **CURRENT TIME** | the time of day, 12-hour: `5.31` is 5:31 |
| L | **PERIOD IN MISSION** | minutes and seconds since **START MISSION**. It stops at **MISSION ACCOMPLISHED**, or when the students go back to the mission list, and stays until the next START MISSION. `0.00` before the first mission; blank while the station program is closed |
| M | **SPEED** | how fast the gripper's tip is moving, in millimetres a second. Blank while no arm is running |

All three show dashes `----` when the panel cannot hear the station
computer.

### Sliders 23-25

Top to bottom:

| | Slider | At the left end | At the right end |
|---|---|---|---|
| 25 | **LIGHTS** (Flashlight): the light on the arm, not the room's lights, which are switch 4. Waits while SCREEN MODE is on | DIM: off | BRIGHT: brightest |
| 23 | **AUDIO** (Volume): the station's sound. Works in SCREEN MODE too | SOFT: quietest | LOUD: loudest |
| 24 | **SPEED** (Speed): the arm's speed, in three steps | SLOW | FAST (the middle is Normal) |

Each slider moves its on-screen twin in CONTROLS. A slider moved on the
screen does not move the panel's, so the two can disagree until the
panel's is moved again. The panel's SPEED has no **Fastest**.

### Buttons 11-13

Top to bottom:

| | Button | Does |
|---|---|---|
| 13 | **SWITCH JOINT** | in Single joint mode: picks the next joint. The chosen joint is shown in colour in the ARM VIEW |
| 12 | **GO REST** (GO TO REST POSE) | the arm goes to its resting pose by itself, ready to be switched off. Does nothing with a tool that has no resting pose |
| 11 | **GO HOME** | the arm goes to its home position by itself. Press again to stop it going |

!!! warning "The arm moves by itself"
    After GO HOME or GO REST, keep hands clear until the arm stops.
    HELP (14) stops it.

## SCREEN MODE { #screen-mode }

With **switch 6, INPUT, off**, the panel works the station's screens
instead of the arm, so students can choose and start missions from the
panel. The arm stays frozen the whole time, light **J** is on, and a
banner at the bottom of each station window says **SCREEN MODE - the arm
is frozen**.

A yellow ring shows which button **OPEN GRIPPER** will press.

| Control | Does |
|---|---|
| **TILT/TURN** (22) | jump the ring to the next button that way: one push, one button |
| **SMALL MOVE** (21) | move the pointer: slow at first, faster while held |
| **BIG MOVE** (20) | scroll the list under the pointer |
| **OPEN GRIPPER** (7) | press what the ring is on. Held, it drags a slider |
| **CLOSE GRIPPER** (8) | go back, or shut a box (its No or Cancel) |
| **HELP** (14) | as always: see [HELP Button](#help-freeze) |
| **AUDIO** (23) | as always |

The ring cannot reach the 3D ARM VIEW. In
[the landing game](exploration-descent.md), SCREEN MODE hands the
panel to the game: the sticks steer, and OPEN GRIPPER fires.

Turn INPUT back **on** to fly the arm again. Hold no stick while turning
it: a stick already held does nothing until it is let go. If HELP (14)
is still lit, the arm stays frozen: press it to let the arm move.

## Unresponsive Parts { #unresponsive-parts }

When one switch, button, stick or slider on the panel does nothing:

1. **Check the mode.** A button that stays dark when pressed does nothing
   in that mode (see [Panel Basics](#panel-basics)). With switch 6, INPUT,
   off, the panel works the screen, not the arm.
2. **Check that THE SCREEN IS IN CHARGE is not ticked**: see
   [SYSTEMS](#systems).
3. **Try the same thing on the screen**, or on the game controller. This
   page gives the screen's name for each part, in brackets.

If it works on the screen but not from the panel, the panel's part or its
wiring may be faulty. Carry on with the screen or the game controller, and
tell whoever looks after the station which part it is, by its number on
this page.

Which pin each part is on, and the programs that check them all:
[Control Panel Wiring](../hardware/control-panel-wiring.md).
