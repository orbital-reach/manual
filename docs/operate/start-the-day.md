# Daily Startup

About **5 minutes**, most of it waiting. Do this before the students arrive.

## Power On at the Wall { #power-on-at-the-wall }

Only if the power was switched off at the wall the evening before (see
[Daily Shutdown](end-the-day.md#power-off-at-the-wall)). Otherwise go
straight to [Switching On](#switching-on).

1. **Release the emergency stop** on the enclosure. The router, which
   makes the enclosure's network, takes about a minute to start, and
   nothing in the enclosure can connect until it has. The camera computer
   starts by itself.
2. **Switch surge protector A on**, under the control station.
3. Go on with [Switching On](#switching-on). If switch 1 does not start
   the station computer, press the computer's own power button: see
   [Computer Stays Off](../fix/computer-and-screens.md#computer-stays-off).

## Switching On { #switching-on }

The station computer is switched off at the end of each day (see
[Daily Shutdown](end-the-day.md#switching-the-computer-off)). The control
panel switches it back on.

1. **Turn switch 1 (OFF / ON) on.** It is the key at the top left of the
   control panel: turn it toward the green dot. The station computer starts, and logs in by itself: there is no
   password to type. Once it is up, its screens show a loading screen that
   says **STANDBY** (*Waiting for program start*).
2. **Turn switch 2 (MONITORS) on.** It is in the **SYSTEMS** region, on
   the left of the panel. The loading screen says **PLEASE WAIT**
   (*Loading Program...*), then the station opens.

If both switches were left on, the station opens by itself once the
computer is up. What every switch on the panel does:
[Control Panel](control-panel.md#power).

Students can do this, and the switches after it, themselves: the
[Startup Checklist](../students/startup-checklist.md) takes them through
switches 1 to 6 and GO HOME.

### Without the Control Panel { #opening-the-station }

If the control panel is not working:

1. Press the station computer's own **power button**. It starts, and
   logs in by itself. With switch 1 off, it shows its plain desktop.
2. Double-click **Arm Station** on the desktop.

![A drawing of the station computer's desktop with three icons: Arm Station, circled, a blue robot arm with a gold star; Power Switches, a red power symbol; and Manual, the Orbital Reach logo](images/desktop-icons.svg)

### The Station's Windows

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

On the control panel, turning **switch 5**, CONTROL ARM, on does the same.
If switch 5 was left on, the station connects the real arm by itself as
soon as the arm is ready.

![The top of the ARM VIEW: SWITCH TO REAL ARM, and ARM POSES, for GO HOME later](images/switch-to-real-arm.png){ .framed width="620" }

## Sending the Arm Home

When you are ready to start, open **ARM POSES** at the top of the ARM VIEW
and press **GO HOME**.

!!! warning "The arm moves by itself"
    When you press GO HOME, the arm moves to its home position on its
    own. Keep hands clear of it until it stops.

The station is now ready for a mission. :material-check-circle:{ style="color: #2e7d32" }

## Startup Problems

| You see | Go to |
|---|---|
| Switch 1 is on, but the station computer stays off | [Computer Stays Off](../fix/computer-and-screens.md#computer-stays-off) |
| The station computer is on, but its screens stay dark | [Dark Screens](../fix/computer-and-screens.md#dark-screens) |
| The screens stay on **STANDBY**, and the station does not open | [Station Not Opening](../fix/computer-and-screens.md#station-not-opening) |
| Nothing in the enclosure comes on: the arm, the camera computer and the room lights all stay off | [Emergency Stop](../maintain/restart-the-station.md#emergency-stop): the emergency stop may still be pressed in; release it |
| Just after the emergency stop is released, nothing connects: the MISSION LOG says NO CONTACT | [Router Starting Up](../fix/messages.md#router-starting-up): wait about a minute |
| Some cameras come on later than others | [Cameras After Startup](../fix/no-camera-picture.md#cameras-after-startup): normal |
| **ARM POWER DID NOT WORK** in the MISSION LOG | [Arm Power Problems](../fix/arm-wont-switch-on.md) |
| SWITCH TO REAL ARM stays grey | [Arm Power Problems](../fix/arm-wont-switch-on.md) |
| The arm is floppy | [Floppy Arm](../fix/arm-is-floppy.md) |
| A camera says **STANDBY** | [No Camera Picture](../fix/no-camera-picture.md) |
| Anything else in red or yellow | [MISSION LOG Messages](../fix/messages.md) |
