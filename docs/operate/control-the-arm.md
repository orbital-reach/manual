# Arm Controls

Students move the arm in three ways: with the **CONTROLS**, the sliders,
sticks and buttons drawn in the main window; with the **game
controller**; or with the **control panel** on the desk. All three do
the same things, and the on-screen controls move along when the other
two are used. This page covers the on-screen controls and the game
controller; the control panel has a page of its own,
[Control Panel](control-panel.md).

Whichever is used, it moves either the real arm or the arm on the
screen: see [Real Arm and Simulation](real-arm-and-screen-arm.md).

!!! note "The keyboard does not move the arm"
    At the station, the keyboard does nothing to the arm. Some missions'
    instructions still name keys, like "keyboard: W": use the controls
    below instead.

## STOP Button

**STOP** is the big red button at the top right of CONTROLS. It is in the
same place in every mode.

- Press it and the arm holds still. The MISSION LOG says **EMERGENCY STOP
  IS ON**, and STOP stays lit.
- Press it **again** to let the arm move.
- On the game controller it is **B**.

Letting go stops the arm too: every stick, and every slider that moves
the arm, springs back to the middle when it is let go, and the arm stops
moving.

## Control Modes { #choose-a-mode }

The mode list is at the right end of the CONTROLS title row.

| Mode | For |
|---|---|
| **Manual mode** | moving the gripper anywhere: the usual mode |
| **Assisted mode** | missions with a path: the arm follows it, and the student pushes it along |
| **Single joint mode** | moving one joint at a time, to untangle the arm |

While the arm is busy on its own, the list says what it is doing:
**Going home**, **Parking** (going to rest) or **Scanning the room**.

The last item, **Startup switches**, is not a mode: it shows the control
panel's startup switches and lights on the screen. Pick a mode to get the
controls back.

## Manual Mode { #manual-mode }

![The CONTROLS in Manual mode, numbered](images/controls-manual.png){ .framed }

1. The mode list
2. **TURN ARM OFF** (see [Real Arm and Simulation](real-arm-and-screen-arm.md))
3. The sticks and sliders (below)
4. **Open** and **Close**: hold to open or close the gripper, a little at a
   time. With the magnet on the arm they say **Magnet off** and **Magnet
   on**, and with the lidar **Pause scan** and **Record scan**: see
   [Arm Tools](change-the-tool.md).
5. **STOP**
6. **Invisible walls**: an invisible box that keeps the arm from hitting
   the enclosure. It is on (lit) when the station opens. **Leave it on.**
7. **Speed**: Slow, Normal, Fast and Fastest. The station always starts at
   Normal.
8. **Head mode**: **Horizontal** keeps the gripper level, **Downward**
   keeps it pointing at the floor, and **Free** lets it point anywhere.
   The choice stays until another is pressed, or until the arm leaves
   Manual mode, which sets it back to Free.
9. **Flashlight**: the light on the arm. All the way left is off. Unlike
   the sticks, it stays where you leave it. It lights the real flashlight
   only while the real arm is being controlled, and says **on the screen
   only** while the arm on the screen is. **not connected** means the
   station cannot reach the real flashlight. It is reached through the
   arm's own computer, so it is not connected while the arm is off.
10. **Volume**: the station's sound.

| Control | What it moves |
|---|---|
| **Local move** (stick) | the gripper left and right, and up and down |
| **Forward and back** (slider) | the gripper towards what it points at, or away |
| **Global move** (stick) | left and right turn the whole arm on its base; up and down tip the wrist |
| **Swing** (slider) | the wrist, turning side to side |
| **Tilt and turn** (stick) | the gripper's aim: tilt up and down, turn left and right |
| **Spin** (slider) | the gripper, spinning round where it points |

## Assisted Mode { #assisted-mode }

![The CONTROLS in Assisted mode](images/controls-assisted.png){ .framed }

For missions that come with a path of waypoints. Picking it opens **PATH**
beside the cameras. **Forward and back** moves the arm along the path to
the next waypoint, or back. Once it has got there, the slider moves the
gripper straight forward and back, to reach round what it is picking up.
**Local move** works as in Manual mode. **◀ Previous** and **Next ▶**
choose the waypoint, and **Going to** shows which one is next.

**The arm needs a step to go to.** Until it has one, **Going to** says
**No steps yet**, and the arm has nothing to move to. To give it one,
right-click the thing in a camera view and choose **Go to**, or pick it in
the list at the bottom of **PATH** and press **ADD**.

## Single Joint Mode

For untangling the arm, one joint at a time. Press a joint's coloured
button under **Pick a joint** (the colours match the arm in the ARM VIEW),
then use **Move this joint**. To leave, pick another mode in the list.

## Game Controller { #the-game-controller }

The game controller is a **Logitech F310**, on a cable to the station
computer. It starts **switched off**. Press the **Logitech button**
in its middle to switch it on or off. The MISSION LOG says **GAME
CONTROLLER ON** or **GAME CONTROLLER OFF**.

![A drawing of the game controller, a Logitech F310: dark blue-grey, with black grips. Each part is named: LT and LB on the left of its top edge, RT and RB on the right; the cross pad, in a round well, and the left stick on the left; the Y, X, B and A buttons and the right stick on the right, B being STOP; BACK, the Logitech button and START across the middle; and MODE, under BACK, whose light beside it should stay off. A switch on its back edge stays on X](images/game-controller.svg)

In Manual mode:

| Game controller | Does |
|---|---|
| Left stick | Global move |
| Right stick, left and right | Swing |
| Hold **LT**, left stick | Local move |
| Hold **LT**, right stick up and down | Forward and back |
| Hold **RT**, left stick | Tilt and turn |
| D-pad left and right | Spin |
| D-pad up and down | one speed faster or slower |
| Hold **LB** / **RB** | open / close the gripper |
| **Y** / **A** / **X** | Head mode: Horizontal / Downward / Free |
| **B** | STOP, and again to let it move |
| **BACK** | go home |
| **START** | Single joint mode |

In **Single joint mode**: the left stick up and down moves the joint, D-pad
left and right picks the joint, **START** goes back to Manual mode.

In **Assisted mode**: the left stick is Local move, the right stick up and
down is Forward and back, and D-pad left and right are Previous and Next.

## Control Panel

Every part of the physical control panel, by its number or letter, and
what it does in each mode: [Control Panel](control-panel.md).
