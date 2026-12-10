# Troubleshooting

Find what you see in the list, and follow its page. Each page starts with
the quickest, safest thing to try. Most problems show first as a message
in the **MISSION LOG**, the strip of messages along the bottom of the
main window (see [Screen Layout](../operate/the-screens.md)), and
[MISSION LOG Messages](messages.md) says what to do about each one.

Jobs that are not the fix for one problem, like restarting the station or
replacing the arm, are in [Maintenance](../maintain/index.md).

## First Checks { #first-checks }

When the station does not start, or nothing seems to work, try these in
order before the list below:

1. **The power at the control station:** surge protectors **A** and
   **B**, under the students' desk, are plugged in and switched on
   ([Control Station](../hardware/power-and-network.md#control-station)).
2. **Switch 1 on the control panel**, the key at its top left, is at ON,
   toward the green dot: see [Switch 1, the Key](control-panel.md#switch-1).
3. **The emergency stop** on the enclosure is released. Pressed, it cuts
   the arm, the camera computer, the room lights and the enclosure's
   network, but not the station computer.
4. **Turn it all off and on again.** Rest the real arm first if it is
   standing (**GO TO REST POSE**). Turn **switch 1** off, and wait for
   the panel to go dark: the station computer has then shut down. If the
   panel stays lit, hold the station computer's power button until the
   computer goes off. Then turn switch 1 on, wait for **STANDBY** on the
   screens, and turn **switch 2**, MONITORS, on, as in
   [Daily Startup](../operate/start-the-day.md).
5. **If the panel does not start the computer,** press the station
   computer's own power button. When the desktop shows, double-click
   **Arm Station**.

## Symptoms

### Station Computer and Power

| What you see | Page |
|---|---|
| The station computer does not come on | [First Checks](#first-checks), above, then [Computer Stays Off](computer-and-screens.md#computer-stays-off) |
| A monitor stays dark | [Dark Screens](computer-and-screens.md#dark-screens) |
| The screens stay on **STANDBY**, and the station does not open | [Station Not Opening](computer-and-screens.md#station-not-opening) |
| The students are told to "restart the station", or several things stop working at once | [Station Restart](../maintain/restart-the-station.md) |
| The station does not respond, and SHUT DOWN does nothing | [Frozen Station](../maintain/restart-the-station.md#station-frozen) |
| **THE POWER WAS CUT** across the top of the screens | [Emergency Stop](../maintain/restart-the-station.md#emergency-stop) |
| Nothing in the enclosure comes on: the arm, the camera computer and the room lights all stay off | [Emergency Stop](../maintain/restart-the-station.md#emergency-stop): first check that the emergency stop is not pressed in, and release it; then that the enclosure's surge protector is switched on |
| Just after the emergency stop is released, or the power comes back, nothing in the enclosure connects | [Router Starting Up](messages.md#router-starting-up): the router takes about a minute to start, and nothing can connect until it has |
| A password, the PIN or the station kit's passphrase is lost, or the password list cannot be opened | [Lost Passwords](lost-passwords.md) |

### Arm

| What you see | Page |
|---|---|
| The arm stopped, or will not move | [Arm Stopped or Not Moving](arm-stopped.md) |
| **THE ARM WAITS FOR THE DOOR** | [Arm Stopped](arm-stopped.md#the-arm-waits-for-the-door): shut the door fully |
| The arm stopped by itself, with nothing in its way | [Arm Stopped](arm-stopped.md#arm-hit-something-and-stopped): it happens now and then, and is normal |
| In Assisted mode, the arm does not move | [Arm Stopped](arm-stopped.md#no-message-no-movement): give it a step to go to first |
| The arm will not switch on, or **ARM POWER DID NOT WORK** | [Arm Power Problems](arm-wont-switch-on.md) |
| The arm is floppy even though it is switched on | [Floppy Arm](arm-is-floppy.md) |
| A part on the arm's end stops working: the wrist camera, lidar, magnet, flashlight or motion sensor | [Cord Slack](../hardware/arm-cords.md#cord-slack): its cord may have pulled out |

### Cameras

| What you see | Page |
|---|---|
| After startup, some cameras come on later than others | [Cameras After Startup](no-camera-picture.md#cameras-after-startup): normal |
| A camera says STANDBY, or shows nothing | [No Camera Picture](no-camera-picture.md) |
| A camera's colours look a little off | [Colour Tint](no-camera-picture.md#colour-tint): normal |

### Controls

| What you see | Page |
|---|---|
| The game controller does nothing | [Game Controller](../operate/control-the-arm.md#the-game-controller): press the Logitech button in its middle |
| The control panel is dark, its displays show `----`, or the MISSION LOG says **CONTROL PANEL DISCONNECTED** | [Control Panel Problems](control-panel.md#what-the-panel-shows) |
| The control panel's lights stay dark, but its controls work | [Panel Lights Dark](control-panel.md#lights-dark) |
| One switch, button, stick or slider on the control panel does nothing | [Unresponsive Panel Parts](control-panel.md#unresponsive-parts) |
| **BLOCK CODE** opens nothing | [Block Coding](../operate/block-coding.md#messages) |

### Sound, Lights, Lidar and Simulation

| What you see | Page |
|---|---|
| No music, or no sound at all | [No Sound](../operate/music-and-sound.md#no-sound): check **Volume** on the screen and **AUDIO** on the control panel, then the computer's own volume, at the top right corner of the screen |
| The sound changes a moment after **Volume** moves | [Volume](../operate/music-and-sound.md#how-loud): normal |
| The room lights do not come on, or do not change | [Room Lighting](../operate/room-lighting.md#lights-not-changing) |
| The lidar's dots do not stay | [Lidar Scanning](../operate/scan-with-the-lidar.md#starting-and-pausing): press **Record scan** |
| A simulation mission shows nothing to pick up | [Simulation Missions](../teach/index.md#simulation-missions): press **SWITCH TO SIMULATION** first |

## Getting Help { #when-to-call-for-help }

If a page's steps did not fix it, stop there. Then:

1. **Search the engineering notes for the words on the screen.** The team
   that built the exhibit wrote down, beside the station's code, what went
   wrong while building it and how each problem was fixed:
   [Engineering Notes](../software/index.md#engineering-notes). On the
   station computer, paste this into a terminal
   ([Terminal Commands](../maintain/type-a-command.md)), but before
   pressing **Enter**, change `the words on the screen` to a few words
   copied from the message, keeping the quote marks:

    ```bash
    grep -rliF "the words on the screen" ~/arm_ws/docs ~/arm_ws/CLAUDE.md
    ```

    It lists the files that hold those words. If it lists nothing, try
    fewer words. Open a file from the **Files** app (**Home**, then
    **arm_ws**, then **docs**), and find the words in it with **Ctrl+F**.
    The notes are written for whoever works on the code, so they are long
    and technical.

2. **Contact the team.** Its members may still answer, but they may have
   moved on, and as the years go by an answer grows less likely: do not
   count on one.

    - **Email:** [davis420ben@gmail.com](mailto:davis420ben@gmail.com)
    - **Text:** 770.688.5304

    Tell them:

    - which page of this manual you followed, and the step where it went wrong
    - what the screen says: a photo of the screen is best
    - what the arm is doing: still, floppy, or moving

## Sharing a Fix { #sharing-a-fix }

When you find a fix this manual does not have, add it, so the next person
finds it here. Press the **pencil** button at the top right of the page it
belongs on: it opens the page in GitHub's editor, and needs a free GitHub
account. Change the text, then follow GitHub's buttons to **Propose
changes** and **Create pull request**. One of the manual's owners checks it
and puts it on the website:
[GitHub Organization](../software/index.md#github-organization).
