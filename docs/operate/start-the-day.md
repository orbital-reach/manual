# Daily Startup

About **5 minutes**, most of it waiting. Do this before the students arrive.

!!! check "To check: draft written by Claude from the station's code"
    The steps and the on-screen messages below were taken from the station's
    software, not watched on the real screen. Before teachers use this page:

    - [ ] Is the station computer ever switched off? If so, add how to turn
          it on and log in, as step 1.
    - [ ] Do the MISSION LOG lines appear in this order when the icon
          switches the arm on?
    - [ ] How long SWITCH TO REAL ARM takes to connect
    - [ ] Replace each "Photo needed" box with a picture.
    - [ ] Once the control panel's startup switches are wired, this page
          changes: switch 1 wakes the computer and switch 2 opens the
          station.

## Opening the Station

Double-click **Arm Station** on the desktop.

!!! photo "Photo needed: the desktop, with the Arm Station icon circled"
    Take a screenshot of the station computer's desktop, and circle the icon.

Two windows open: the **main window** with the missions and controls, and
the **cameras window**. [Screen Layout](the-screens.md)
shows what is in each.

## Arm Power-On

If the arm and the camera computer are off, the station switches them on by
itself. **The arm takes about two minutes.** You do not need to press
anything. Watch the **MISSION LOG** at the bottom of the main window:

1. **REAL ARM STARTING UP** while it switches on. If the arm was already
   on, this line is skipped.
2. **CONTROLLING THE ARM ON SCREEN** once it is ready.

The real arm is now on, but it is **not** being controlled. The controls
move the arm **on the screen**, in the simulation, and nothing a student
does there moves the real arm. Students can practise like this as long as
you like. See [Real Arm and Simulation](real-arm-and-screen-arm.md).

## Connecting the Real Arm

1. Press **CHOOSE A MISSION**, so that the ARM VIEW slides out on the left.
2. At the top of the ARM VIEW, press **SWITCH TO REAL ARM**, then **Yes**.

    The arm does not move. The MISSION LOG says **REAL ARM ON**, and the
    cameras window changes from the simulation's views to the real cameras.

![The top of the ARM VIEW: SWITCH TO REAL ARM, and ARM POSES, for GO HOME later](images/switch-to-real-arm.png){ .framed width="620" }

## Sending the Arm Home

When you are ready to start, open **ARM POSES** at the top of the ARM VIEW
and press **GO HOME**.

!!! warning "The arm moves by itself"
    When you press GO HOME, the arm moves to its home position on its
    own. Keep hands clear of it until it stops.

The station is now ready for a mission. :material-check-circle:{ style="color: #2e7d32" }

## Startup Problems { #unexpected-messages }

| You see | Go to |
|---|---|
| The station computer stays off, or its screens stay dark | [Station Computer and Screens](../fix/computer-and-screens.md) |
| The screens stay on **STANDBY**, and the station does not open | [Station Not Opening](../fix/computer-and-screens.md#station-not-opening) |
| Some cameras come on later than others | [Cameras After Startup](../fix/no-camera-picture.md#cameras-after-startup): normal |
| **ARM POWER DID NOT WORK** in the MISSION LOG | [Arm Power Problems](../fix/arm-wont-switch-on.md) |
| SWITCH TO REAL ARM stays grey | [Arm Power Problems](../fix/arm-wont-switch-on.md) |
| The arm is floppy | [Floppy Arm](../fix/arm-is-floppy.md) |
| A camera says **STANDBY** | [No Camera Picture](../fix/no-camera-picture.md) |
| Anything else in red or yellow | [MISSION LOG Messages](../fix/messages.md) |
