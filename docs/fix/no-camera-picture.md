# No Camera Picture

The four corner cameras are run by a small **camera computer**, separate
from the station computer. The station switches it on when it opens. The
**Wrist** and **Overhead** cameras are not on it: they plug into the
arm's USB strip, and the station reads them through the arm's own
computer (see [Arm Cords](../hardware/arm-cords.md)).

!!! check "To check"
    - [ ] Where the camera computer and the cameras' cables are (photos)
    - [ ] That the Wrist and Overhead cameras come back by themselves after
          the arm is switched off and on again (not yet seen)
    - [ ] How long the slowest camera can take after startup

## Cameras After Startup { #cameras-after-startup }

When the station opens, the cameras do not all come on at once, and some
take longer than others. A camera on **STANDBY** in the first few minutes
is normal. The MISSION LOG says **(name) CAMERA ON** as each one comes.
Only if one stays on STANDBY well after the others have come on, go on to
[One Camera on STANDBY](#one-camera-on-standby).

## Picture Labels

| It says | Meaning | What to do |
|---|---|---|
| **STANDBY** | no picture is coming from this camera | see below |
| **WAITING** | the camera is on, but its picture has paused | wait: it comes back by itself |
| **CAMERA FEED OFF** | the camera feed is switched off: switch 3, **CAMERA**, on the control panel, or **3 CAMERA FEED** under Startup switches on the screen | switch it back on |
| *Starting the simulation...* | the SIMULATION side is still starting | wait a few seconds |

Also check the switch at the top of the cameras window: **SIMULATION**
shows views inside the simulation, not the real cameras. While the
controls move the arm on the screen, the window shows SIMULATION.

## All Cameras on STANDBY

1. Look at the MISSION LOG. **CAMERAS STARTING UP** means the camera
   computer is still waking up: wait about a minute.
2. Otherwise press **RESTART CAMERAS** at the top left of the cameras
   window, then **Yes**. Every camera goes dark for **about two minutes**,
   then comes back by itself. If the camera computer is off, the button
   says **TURN CAMERAS ON** instead.
3. If the line under the button says *The camera computer did not come
   back on* or *their power switch is not answering*, call for help.
4. If the camera computer has failed for good, it can be replaced:
   [Camera Computer Replacement](../maintain/replace-the-camera-computer.md).

## One Camera on STANDBY

It may come back by itself (the MISSION LOG then says **(name) CAMERA
ON**). If it does not:

- **The Wrist or Overhead camera:** these two work only while the real
  arm is on, and **RESTART CAMERAS** does not restart them. Check that
  the arm is on. If it is, check that the camera's cord is in its own
  socket on the arm's USB strip, with the arm's plug off: see
  [Arm Cords](../hardware/arm-cords.md#base-connections).
- **A corner camera:** try **RESTART CAMERAS** once. If it is still on
  STANDBY afterwards, [call for help](index.md#when-to-call-for-help).

## Colour Tint { #colour-tint }

A camera's picture is sometimes a little off in colour. The cameras
adjust their colours by themselves as the light changes, and a slight
tint is part of that. Nothing needs fixing.
