# The control panel, part by part { .no-section-numbers }

Every switch, button, stick, knob, slider, light and display on the
control panel, and what it does. Find the part's number or letter in the
picture, then look it up in the [index](#index) below.

!!! photo "Photo needed: the control panel, each part labelled with its number or letter"
    Save it as `docs/operate/images/control-panel-labelled.png` and
    replace this box with:
    `![The control panel, labelled](images/control-panel-labelled.png){ .framed }`

!!! check "To check: draft written by Claude from the station's code"
    Taken from the station's software and the panel's notes in the
    project's `docs/control-panel.md`. Before teachers use this page:

    - [ ] **The numbers 15 to 25 and the letters K to M are suggestions.**
          Switches 1-6, buttons 7-14 and lights A-J are the panel's own
          numbering. Use the picture's labels wherever they differ.
    - [ ] Where **switch 1**, the **master switch** and the **Help / Freeze
          button (14)** sit: no region was given for them.
    - [ ] Write the names exactly as printed on the panel, where they
          differ from the ones here.
    - [ ] Try every control in each mode, and correct anything described
          wrongly. Assisted mode has not yet been tried from the panel.
    - [ ] With the magnet or the lidar on the arm: do **Open** and
          **Close** do what the on-screen buttons do then?
    - [ ] **The displays (K, L, M)** have not yet been seen working.

## How the panel is laid out

Coloured outlines split the panel into five regions:

| Region | Outline | Where | Holds |
|---|---|---|---|
| [Status & Mode](#status-mode) | purple | top | lights A-E, the Head knob (17) and the Mode knob (18) |
| [Systems](#systems) | orange | left | switches 2-6, each with its light F-J beside it |
| [Mission](#mission) | light blue | centre | the displays K-M, the sliders 23-25, and Go home, Go to rest and Switch joint (11-13) |
| [Arm](#arm) | blue-purple | right | Turn left and Turn right (15, 16) and the Tilt and turn stick (22) |
| [Flight](#flight) | yellow | bottom | the Rotate knob (19), the Move and Aim sticks (20, 21), Open and Close gripper (7, 8), Forward and Backward (9, 10) |

## Find a part by its number or letter { #index }

| | Name | Region |
|---|---|---|
| 1 | POWER switch | [Power](#power) |
| 2 | SCREENS switch: the station program | [Systems](#systems) |
| 3 | CAMERA FEED switch | [Systems](#systems) |
| 4 | LIGHTS switch | [Systems](#systems) |
| 5 | REAL ARM switch | [Systems](#systems) |
| 6 | SCREEN MODE switch | [Systems](#systems) |
| 7 | Open gripper | [Flight](#flight) |
| 8 | Close gripper | [Flight](#flight) |
| 9 | Forward | [Flight](#flight) |
| 10 | Backward | [Flight](#flight) |
| 11 | Go home | [Mission](#mission) |
| 12 | Go to rest | [Mission](#mission) |
| 13 | Switch joint | [Mission](#mission) |
| 14 | Help / Freeze, the big round button | [Help / Freeze](#help-freeze) |
| 15 | Turn left | [Arm](#arm) |
| 16 | Turn right | [Arm](#arm) |
| 17 | Head knob, the left 3-way switch | [Status & Mode](#status-mode) |
| 18 | Mode knob, the right 3-way switch | [Status & Mode](#status-mode) |
| 19 | Rotate knob | [Flight](#flight) |
| 20 | Move stick | [Flight](#flight) |
| 21 | Aim stick | [Flight](#flight) |
| 22 | Tilt and turn stick | [Arm](#arm) |
| 23 | Volume slider | [Mission](#mission) |
| 24 | Arm speed slider | [Mission](#mission) |
| 25 | Flashlight slider | [Mission](#mission) |
| A | STATION COMPUTER light | [Status & Mode](#status-mode) |
| B | CAMERA COMPUTER light | [Status & Mode](#status-mode) |
| C | ARM light | [Status & Mode](#status-mode) |
| D | DOOR light | [Status & Mode](#status-mode) |
| E | FROZEN light | [Status & Mode](#status-mode) |
| F-J | The lights beside switches 2-6 | [Systems](#systems) |
| K | Current time display | [Mission](#mission) |
| L | Mission time display | [Mission](#mission) |
| M | Speed display | [Mission](#mission) |

## Before you start: three things to know

- **Switch 6 decides what the panel drives.** Switch 6 **on**: the panel
  flies the arm. Switch 6 **off**: SCREEN MODE, where the arm is frozen
  and the sticks work the screen instead. See [SCREEN MODE](#screen-mode).
- **The sticks are all or nothing.** Each push is full speed, however
  gently it is pushed. Near anything, set the Arm speed slider (24) to
  the bottom, Slow.
- **Most buttons light up while they are held** and doing something. A
  button that stays dark when pressed is not doing anything in that mode.

## Help / Freeze: the big stop button { #help-freeze }

**14, the big round button.** Press it and the arm freezes where it is.
Press it **again** to let the arm move. It is the same as **STOP** on
the screen and **B** on the game controller, and it works in every mode,
SCREEN MODE included, even when the screen has taken charge of the panel.

Its light stays on while the arm is frozen by it. Light E (FROZEN) is on
whenever the arm is frozen, by anything.

## Power: switch 1 and the master switch { #power }

**Switch 1, POWER.**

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
    Turning switch 1 or switch 2 off switches the real arm off where it
    is, and a standing arm may fall. If the arm is not resting, the screen
    asks first, with **THE ARM IS STILL STANDING**: turn the switch back
    on, press **Go to rest** (12), wait for the arm to settle, then turn
    the switch off again.

## Status & Mode: lights and two knobs { #status-mode }

Purple outline, top of the panel.

### Lights A-E

| | Light | Off | Blinking | Steady |
|---|---|---|---|---|
| A | STATION COMPUTER | off | starting up, or shutting down after switch 1 goes off | up and running |
| B | CAMERA COMPUTER | off | slowly: starting up or shutting down | up |
| C | ARM | the arm's computer is off | slowly: switching on and connecting. **Fast: the real arm is pushing against something** | ready to fly |
| D | DOOR | the door is shut | slowly: open, with the arm off. **Fast: open, with the arm on** | |
| E | FROZEN | the arm can move | | the arm is frozen: by Help, by STOP on the screen, or by SCREEN MODE |

No light on the panel flashes three times a second or faster.

### 17, the Head knob (the left 3-way switch)

In **Manual mode**, where the gripper points while it moves:

| Left | Middle | Right |
|---|---|---|
| **Downward**: the gripper keeps pointing at the floor | **Free**: the gripper can point anywhere | **Horizontal**: the gripper stays level |

### 18, the Mode knob (the right 3-way switch)

| Left | Middle | Right |
|---|---|---|
| **Single joint mode**: one joint at a time | **Manual mode**: the usual mode | **Assisted mode**: the arm follows a mission's path |

The modes are described in [Move the arm](control-the-arm.md#choose-a-mode).

Both knobs light up while the panel is flying the arm (switch 6 on).

!!! note "The knobs act only when turned"
    A knob sends its choice when it is turned, not all the time. If the
    mode or the head mode is changed on the screen, the knob does not
    follow, and leaving Manual mode sets the head mode back to Free. To
    make the knob count again, turn it away and back.

## Systems: startup switches 2-6 { #systems }

Orange outline, left side of the panel. Each switch has its light beside
it: F beside 2, G beside 3, H beside 4, I beside 5, J beside 6.

Lights F-I all work the same way: **off** with the switch off,
**blinking** while what it switched on gets ready, **steady** once ready.

| Switch | On | Off | Its light is steady once |
|---|---|---|---|
| **2, SCREENS** | opens the station program: the loading screen says **PLEASE WAIT**, then the two station windows open | runs **SHUT DOWN**: the real arm, the camera computer and the room's lights switch off, the program closes, and the loading screen comes back | **F**: the station is ready |
| **3, CAMERA FEED** | shows the cameras | every camera picture says **CAMERA FEED OFF**. The cameras keep running | **G**: a real camera's picture is on the screen |
| **4, LIGHTS** | the room's lights show what the station or the mission asks for | the room's lights go dark | **H**: the lights' controller answers |
| **5, REAL ARM** | flies the real arm, and the cameras window shows the real cameras. If the real arm is off, switches it on first: **about two minutes, then it moves home by itself** | flies the arm on the screen instead, and the cameras window shows the simulation's views. The real arm stays where it is | **I**: the real arm is connected |
| **6, SCREEN MODE** | the panel flies the arm | **SCREEN MODE**: the arm freezes, and the panel works the screen | **J** is on in SCREEN MODE (switch 6 off) |

Switch 2 off asks first if the real arm is standing: see
[Power](#power). Switch 5 acts once each time it is flipped: if the arm
is switched to the other one on the screen afterwards, the switch does
not follow. The screen has its own switches 3, 4 and 5, under **Startup
switches** in the CONTROLS mode list, and they follow the panel's.

!!! note "THE SCREEN IS IN CHARGE"
    Under **Startup switches** on the screen there is a box, **THE SCREEN
    IS IN CHARGE**, behind the PIN. When it is ticked, the station
    ignores the panel's switches 3-6, sticks and buttons: only switches 1
    and 2, and Help / Freeze, still work. If the whole panel seems dead,
    check this box first.

## Mission: displays, sliders and buttons 11-13 { #mission }

Light blue outline, centre of the panel.

### Displays K-M

| | Display | Shows |
|---|---|---|
| K | Current time | the time of day, 12-hour: `5.31` is 5:31 |
| L | Mission time | minutes and seconds since **START MISSION**. It stops at **MISSION ACCOMPLISHED**, or when the students go back to the mission list, and stays until the next START MISSION. `0.00` before the first mission; blank while the station program is closed |
| M | Speed | how fast the gripper's tip is moving, in millimetres a second. Blank while no arm is running |

All three show dashes `----` when the panel cannot hear the station
computer.

### Sliders 23-25

| | Slider | Bottom | Top |
|---|---|---|---|
| 23 | **Volume**: the station's sound. Works in SCREEN MODE too | quietest | loudest |
| 24 | **Arm speed**, in three steps | Slow | Fast (the middle is Normal) |
| 25 | **Flashlight**: the light on the arm. Waits while SCREEN MODE is on | off | brightest |

Each slider moves its on-screen twin in CONTROLS. A slider moved on the
screen does not move the panel's, so the two can disagree until the
panel's is moved again. The panel's Arm speed has no **Fastest**.

### Buttons 11-13

| | Button | Does |
|---|---|---|
| 11 | **Go home** | the arm goes to its home position by itself. Press again to stop it going |
| 12 | **Go to rest** | the arm goes to its resting pose by itself, ready to be switched off. Does nothing with a tool that has no resting pose |
| 13 | **Switch joint** | in Single joint mode: picks the next joint. The chosen joint is shown in colour in the ARM VIEW |

!!! warning "The arm moves by itself"
    After Go home or Go to rest, keep hands clear until the arm stops.
    Help / Freeze (14) stops it.

## Arm: turning and tilting { #arm }

Blue-purple outline, right side of the panel.

| | Control | Manual mode | Single joint mode | Assisted mode | SCREEN MODE |
|---|---|---|---|---|---|
| 15 | **Turn left** | swing the wrist left, while held | the previous joint | the previous waypoint | nothing |
| 16 | **Turn right** | swing the wrist right, while held | the next joint | the next waypoint | nothing |
| 22 | **Tilt and turn** stick | the gripper's aim: tilt it up and down, turn it left and right | up and down move the chosen joint | nothing | jump to the next button that way |

## Flight: the Move and Aim sticks, and the gripper { #flight }

Yellow outline, along the bottom of the panel.

| | Control | Manual mode | Single joint mode | Assisted mode | SCREEN MODE |
|---|---|---|---|---|---|
| 20 | **Move** stick | **Local move**: the gripper left and right, up and down | up and down move the chosen joint | Local move | scroll |
| 21 | **Aim** stick | **Global move**: left and right turn the whole arm on its base; up and down tip the wrist | up and down move the chosen joint | nothing | moves the pointer |
| 9 | **Forward** | the gripper towards what it points at, while held | nothing | along the path, then straight forward | nothing |
| 10 | **Backward** | the gripper away from what it points at, while held | nothing | back along the path | nothing |
| 7 | **Open gripper** | opens the gripper a little at a time, while held | the same | the same | presses the button the ring is on |
| 8 | **Close gripper** | closes the gripper a little at a time, while held | the same | the same | back, or shuts a box |
| 19 | **Rotate knob** | spins the gripper round where it points, a little each click | nothing | nothing | nothing |

The names Local move, Global move, Swing and Spin are the on-screen
controls' names: see [Move the arm](control-the-arm.md#manual-mode).

## SCREEN MODE: the panel works the screens { #screen-mode }

With **switch 6 off**, the panel works the station's screens instead of
the arm, so students can choose and start missions from the panel. The
arm stays frozen the whole time, light **J** is on, and a banner at the
bottom of each station window says **SCREEN MODE - the arm is frozen**.

A yellow ring shows which button **Open gripper** will press.

| Control | Does |
|---|---|
| **Tilt and turn** (22) | jump the ring to the next button that way: one push, one button |
| **Aim** (21) | move the pointer: slow at first, faster while held |
| **Move** (20) | scroll the list under the pointer |
| **Open gripper** (7) | press what the ring is on. Held, it drags a slider |
| **Close gripper** (8) | go back, or shut a box (its No or Cancel) |
| **Help / Freeze** (14) | as always: see [Help / Freeze](#help-freeze) |
| **Volume** (23) | as always |

The ring cannot reach the 3D ARM VIEW. In
[the landing game](exploration-descent.md), SCREEN MODE hands the
panel to the game: the sticks steer, and Open gripper fires.

Turn switch 6 back **on** to fly the arm again. Hold no stick while
turning it: a stick already held does nothing until it is let go. If the
Help / Freeze button (14) is still lit, the arm stays frozen: press it
to let the arm move.
