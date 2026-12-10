# MISSION LOG Messages

The **MISSION LOG** is the strip along the bottom of the main window. Its
big line says what matters most right now: **green** when all is well,
**yellow** for something to watch, **red** when something is wrong. Under
it is the newest thing that happened. Press **▲** at its right end to see
the history of what has happened, each line with its time.

**Click any message** to see what it means, in words for the students.
The explanation ends with the page of this manual that covers it, for
example *(Manual: Station Restart)*: find that title in the menu on
the left, or in the binder.

![A red message in the MISSION LOG, clicked to show what it means](images/log-problem.png){ .framed }

This page has every message, and what **you** do about it. The students'
explanations often end "ask a grown-up": that is you, and this is what to
do.

## Arm

| Message | What it means | What to do |
|---|---|---|
| **ALL SYSTEMS GO** | ready | nothing |
| **ARM ONLINE** | the arm is listening and reporting where it is | nothing |
| **WAKING UP THE ARM** | its controls are still starting | wait a few seconds |
| **THE ARM DID NOT WAKE UP** | part of the arm's controls did not start | [restart the station](../maintain/restart-the-station.md) |
| **THE ARM IS NOT RESPONDING** | the arm stopped listening to the controls | [restart the station](../maintain/restart-the-station.md) |
| **LOST TRACK OF THE ARM** | the station cannot tell where the arm is, so it will not move it | check the arm's power cord and its network cable to the router are pushed in (see [Arm Cords](../hardware/arm-cords.md#base-connections)), then [restart the station](../maintain/restart-the-station.md) |
| **EMERGENCY STOP IS ON** | someone pressed STOP | press **STOP** again to let the arm move |
| **ARM AT THE INVISIBLE WALL** | it is as far as it may go that way | steer it back the other way |
| **THE ARM IS PUSHING ON SOMETHING** | the arm feels something in its way | fine while picking something up; otherwise steer it back the way it came |
| **ARM IS PUSHING HARD ON SOMETHING** | it pushed hard | let go of the controls, then steer it gently back |
| **ARM HIT SOMETHING AND STOPPED** | it pushed hard and stopped itself | see [Arm Stopped](arm-stopped.md) |
| **CONTROLS CONNECTED** | the controls reach the arm | nothing |
| **CONTROLS UNPLUGGED** | the station is not hearing its own controls. It is not about the control panel's cable: the on-screen controls send all the time, so an unplugged panel does not show this | if it stays, [restart the station](../maintain/restart-the-station.md) |

## Real Arm Power

| Message | What it means | What to do |
|---|---|---|
| **REAL ARM STARTING UP** | the arm is switching on (about two minutes) | wait, hands clear |
| **REAL ARM ON** | the real arm is connected: the controls move it | nothing |
| **CONTROLLING THE ARM ON SCREEN** | the real arm is on, left where it was; the controls move the arm on the screen | to use the real arm, **SWITCH TO REAL ARM** ([how](../operate/real-arm-and-screen-arm.md)) |
| **REAL ARM SWITCHING OFF** | the arm is switching off where it is | hands clear |
| **REAL ARM OFF** | the real arm is off; the controls move the arm on the screen | **TURN ARM ON** if you need it |
| **ARM POWER DID NOT WORK** | the arm could not be switched on or off | see [Arm Power Problems](arm-wont-switch-on.md) |
| **COULD NOT SWITCH TO THE SCREEN** | the controls still move the real arm | try again; if it fails, [restart the station](../maintain/restart-the-station.md) |

## Device Connections { #network }

The station checks every few seconds that it can reach each device. These
lines come back by themselves once the device answers again.

| Message | What it means | What to do |
|---|---|---|
| **ARM CONNECTED** | the station can reach the arm | nothing |
| **NO CONTACT WITH THE ARM** | the arm is off, unplugged, or cut off from the network | check the arm's power cord and its network cable to the router (see [Arm Cords](../hardware/arm-cords.md#base-connections)) |
| **CAMERA COMPUTER CONNECTED** | the station can reach the camera computer | nothing |
| **NO CONTACT: CAMERA COMPUTER** | the camera computer is off, unplugged, or cut off | press **RESTART CAMERAS** (or **TURN CAMERAS ON**); see [No Camera Picture](no-camera-picture.md) |
| **LIGHTS CONNECTED** | the station can reach the room lights | nothing |
| **NO CONTACT WITH THE LIGHTS** | the lights board has no power, or has dropped off the exhibit's Wi-Fi | check the lights' plug (smart plug 3); they come back by themselves once they answer |
| **THE POWER WAS CUT** | the arm, the cameras and the lights stopped answering at once: the emergency stop was pressed, or the enclosure lost its power | when it is safe, release the emergency stop and check the enclosure's surge protector is switched on, then press **RESTART EVERYTHING**: see [Station Restart](../maintain/restart-the-station.md#emergency-stop) |
| **THE POWER IS BACK** | everything that lost its power answers again | nothing |

### Router Starting Up { #router-starting-up }

The **router** makes the exhibit's own network, and the emergency stop
cuts its power with everything else in the enclosure. When the power
comes back, after the emergency stop is released or after a power cut,
the router takes **about a minute** to start. Until it has, nothing can
connect: the arm, the camera computer, the lights and the smart plugs
all fail to answer, and the NO CONTACT lines above are expected.

Wait for it. They come back by themselves once the router is up. If
something has still not connected a few minutes later, restart the
station: see [Station Restart](../maintain/restart-the-station.md).

## Cameras

| Message | What it means | What to do |
|---|---|---|
| **(name) CAMERA ON** | that camera is sending pictures | nothing |
| **(name) CAMERA OFF** | that camera stopped | it often comes back by itself; if not, see [No Camera Picture](no-camera-picture.md) |
| **CAMERA COMPUTER ON** | the camera computer is awake | pictures appear in a moment |
| **CAMERAS STARTING UP** | it is waking up | wait about a minute |
| **RESTARTING THE CAMERAS** | someone pressed RESTART CAMERAS | wait about two minutes |
| **CAMERA COMPUTER OFF** | no pictures | press **TURN CAMERAS ON** |
| **CAMERA POWER DID NOT WORK** | it could not be switched | see [No Camera Picture](no-camera-picture.md) |

## Game Controller and Control Panel

| Message | What it means | What to do |
|---|---|---|
| **GAME CONTROLLER ON** / **OFF** | the Logitech button in its middle was pressed | press it again to switch |
| **GAME CONTROLLER DISCONNECTED** | the station stopped hearing it | check its cable, then press the Logitech button |
| **CONTROL PANEL ON** / **OFF** | its switch was moved | move it back to switch |
| **CONTROL PANEL DISCONNECTED** | the station stopped hearing it | check the panel is switched on and its cable is in: see [Control Panel Problems](control-panel.md#what-the-panel-shows) |

## Flashlight, Door and Mission Progress

| Message | What it means | What to do |
|---|---|---|
| **FLASHLIGHT CONNECTED** | the light on the arm answers | nothing |
| **NO CONTACT WITH THE FLASHLIGHT** | the station cannot reach it | check its cable; if it is plugged into the arm, the arm has to be on |
| **THE DOOR IS OPEN** | the enclosure door is open. The real arm stays still until it is shut | shut it fully |
| **THE DOOR IS SHUT** | | nothing |
| **THE ARM WAITS FOR THE DOOR** | the real arm stays still: the door is open, or the station cannot tell that it is shut | see [Arm Stopped](arm-stopped.md#the-arm-waits-for-the-door) |
| **THE ARM CAN MOVE AGAIN** | the door is shut; the arm waits to be steered | steer it, or press GO HOME again if it was going home |
| **MISSION: (name)** | a mission started | |
| **STEP 2 OF 4** | the step the class is on | |
| **MISSION ACCOMPLISHED** | every step done | |

## Block Code

| Message | What it means | What to do |
|---|---|---|
| **BLOCK CODE ON** / **OFF** | block code was switched on or off | nothing |
| **PROGRAM CONNECTED** | a block program can move the arm | press the red stop sign in TurboWarp, or **STOP**, to stop it |
| **PROGRAM NOT DRIVING** | TurboWarp was closed, or block code switched off | nothing |
| **BLOCK CODE DISCONNECTED** | the part that runs block programs stopped | [restart the station](../maintain/restart-the-station.md) |
