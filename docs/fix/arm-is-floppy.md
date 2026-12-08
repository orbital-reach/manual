# Floppy Arm

**What you see:** the arm is switched on, but it is floppy: its joints move
easily by hand. Switched on, it is normally **stiff**. The screen may also
say *The arm did not start up* or *the station could not connect to it*.

**Most likely cause:** a loose wire in the **gripper's cable**. The gripper's
motor shares one line with all of the arm's motors, so a single loose wire
there stops the whole arm from answering.

!!! warning "Restarting will not fix this one"
    Switching the arm off and on again, however many times, does not help
    while a wire is loose. Check the cable first.

!!! check "To check: draft written by Claude from the engineering notes"
    Taken from the one time this happened (20 October 2026). Before teachers
    use this page:

    - [ ] Step 1: is it safe for a teacher to test the arm by hand while it
          is switched on?
    - [ ] Step 2: SHUT DOWN switching a floppy arm off has not been seen
          (it was worked out from the station's code, 2026-12-08)
    - [ ] Step 6: what should a teacher do if the arm is stiff without the
          gripper? (Can classes go on without it?)

## Gripper Cable Check

1. **Check that it really is floppy.** Gently try to move the arm's tip
   by hand. If it holds firm, this is not your problem: go back to
   [Troubleshooting](index.md).

2. **Switch the arm off with SHUT DOWN.** After a start that failed, the
   station's arm power button offers **TURN ARM ON** again, not TURN ARM
   OFF. Press **SHUT DOWN** at the top right of the main window, type the
   PIN, and press **Yes**: it switches the arm off, with the camera
   computer and the room lights, and closes the station (see
   [Daily Shutdown](../operate/end-the-day.md#shut-down)). If it says
   **COULD NOT SHUT DOWN**, choose **CLOSE ANYWAY**, then switch the arm's
   plug off with the [Power Switches Icon](../maintain/power-switches.md).

3. **With the power off, check the gripper's cable.** Push every wire fully
   into its socket, at both ends.

    !!! photo "Photo needed: the gripper's cable and its plug, close up"
        Show where it plugs in, and what a fully seated plug looks like.

    !!! danger "Only with the power off"
        Never plug or unplug the gripper's cable while the arm is on.

4. **Check the arm's power cord** is pushed firmly in.

5. **Switch the arm back on** by opening the station again: turn switch
   2 off and on again, or double-click **Arm Station** (see
   [Daily Startup](../operate/start-the-day.md)). The station switches the
   arm on by itself, which takes about two minutes. Keep hands clear,
   then check it is stiff.

6. **Still floppy?** Switch the arm off again as in step 2, unplug the
   gripper's cable completely, and open the station again. If the arm is
   stiff now, the gripper
   or its cable is the problem: leave it unplugged and
   [call for help](index.md#when-to-call-for-help).

??? info "Why one loose wire stops everything (for the curious)"
    The arm's motors and the gripper's motor all hang on one shared line,
    and the arm's computer talks to each of them over it. The one time this
    happened, one wire of the gripper's cable was out of its socket: none
    of the motors answered, and the arm was floppy. Several restarts, and
    unplugging the arm's power cord, changed nothing. With the gripper's cable unplugged completely, the arm came
    back stiff.

    Engineering notes: `docs/mycobot-hardware.md`, section 13, "A dead
    motor line looks like a slow boot".
