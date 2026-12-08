# Arm Stopped or Not Moving

First look at the **MISSION LOG** at the bottom of the main window: it
usually says why.

## EMERGENCY STOP IS ON

Someone pressed **STOP**, and it is lit. Press **STOP** again to let the
arm move (**B** on the game controller).

**STOP pressed while the arm was going home or to its rest pose** stops it
where it is, and the mode list still says **Going home** or **Parking**.
Press STOP again, and the arm carries on to where it was going, by
itself. To call the move off instead, press **GO HOME** (or **GO TO REST
POSE**) again first, then STOP: the arm then stays where it is.

## THE ARM WAITS FOR THE DOOR { #the-arm-waits-for-the-door }

The enclosure's door is open, or not fully shut, so the real arm stays
still: nothing the students do moves it, the gripper included. The arm on
the screen is never held.

1. **Shut the door fully.** The MISSION LOG says **THE DOOR IS SHUT** and
   **THE ARM CAN MOVE AGAIN**.
2. **Steer the arm again.** It does not set off by itself when the door
   shuts. Anything it was doing by itself (GO HOME, GO TO REST POSE, SCAN
   THE ROOM) stopped when the door opened: press it again.

**The door is shut, but the arm still waits?** The door's switch is
wired to the flashlight's board (see
[Flashlight and Door Switch](../hardware/index.md#flashlight-and-door-switch)).
If the MISSION LOG says **NO
CONTACT WITH THE FLASHLIGHT**, the station cannot tell that the door is
shut, so the arm waits: check that board's cord (see
[Arm Cords](../hardware/arm-cords.md)). Just after the arm switches on,
it also waits until that board has started.

!!! warning "If the door's switch is broken"
    In **Options** (mission list, PIN), **Don't stop the arm when the door
    is open** lets the real arm move with the door open. **It stays that
    way until someone unticks it, even after the station closes.** Keep
    hands out of the enclosure while it is ticked.

## ARM AT THE INVISIBLE WALL

The arm is as far as it is allowed to go that way: an invisible box keeps
it off the enclosure. Steer it back the other way and it moves again.

Check that **Invisible walls** in CONTROLS is lit. It should always be on.

## ARM HIT SOMETHING AND STOPPED

The arm pushed hard against something, so it stopped itself.

**Sometimes it stops when it has hit nothing.** The arm cannot see what
it touches: it feels a hit through its motors, and now and then it feels
one that is not there. That is normal, and so is a **PUSHING** message
(below) with nothing in the way. Look into the enclosure to be sure, then
carry on from step 2.

1. Look into the enclosure. If something is caught, decide how to back
   away from it before moving.
2. Press **STOP** to let the arm move again.
3. Steer it gently back the way it came, at **Slow** speed.

!!! warning "If it keeps stopping when it has hit nothing"
    Tell whoever looks after the station. In **Options** (mission list,
    PIN), **Don't stop the arm when it hits hard** switches this stop off.
    Hits still show in red, but the arm no longer stops itself. **It stays
    off until someone unticks it, even after the station closes.** Use it
    only as a last resort, and watch the arm closely while it is off.

## ARM IS PUSHING (HARD) ON SOMETHING

If the arm is picking something up, carry on gently. If not, let go of the
controls and steer it back the way it came.

## No Message, No Movement

| Check | Fix |
|---|---|
| Does the MISSION LOG say **CONTROLLING THE ARM ON SCREEN**? | The controls are moving the arm on the screen: see [Real Arm and Simulation](../operate/real-arm-and-screen-arm.md) |
| Is the game controller switched on? | Press its **Logitech button**: the log says **GAME CONTROLLER ON** |
| Is the enclosure's door fully shut? | Shut it: see [THE ARM WAITS FOR THE DOOR](#the-arm-waits-for-the-door) |
| Is the mode list showing **Going home** or **Parking**? | The arm is moving by itself: wait for it to finish |
| In **Assisted mode**, does **Going to** in CONTROLS say **No steps yet**? | The arm has nothing to move to. Give it a step first: right-click the thing in a camera view and choose **Go to**, or pick it at the bottom of **PATH** and press **ADD**. See [Assisted Mode](../operate/control-the-arm.md#assisted-mode) |
| Is the arm floppy? | See [Floppy Arm](arm-is-floppy.md) |
| Does one control on the control panel do nothing? | Try the same control on the screen: see [Unresponsive Panel Parts](../operate/control-panel.md#unresponsive-parts) |
| Still nothing | [Station Restart](../maintain/restart-the-station.md) |

!!! check "To check"
    - [ ] Watch the door hold the real arm once: open the door while
          flying, then shut it, and check both messages
