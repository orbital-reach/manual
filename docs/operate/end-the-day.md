# Daily Shutdown

After the last group: lower the arm, then press **SHUT DOWN**, which
switches the arm, the camera computer and the room lights off and
closes the station. Then switch the station computer off with
**switch 1** on the control panel. About **3 minutes**. You need the
station [PIN](the-pin.md).

## Resting the Arm

If the real arm is being controlled, open **ARM POSES** at the top of the
ARM VIEW and press **GO TO REST POSE**. The arm goes home, then down into
its resting position. Wait for it to stop.

!!! danger "Why rest it first"
    SHUT DOWN switches the arm off **where it is**. With its power off the
    arm goes limp, and if it is standing up it may fall and damage itself.

If the controls are moving the arm on the screen, press **SWITCH TO REAL
ARM** first, then GO TO REST POSE. See
[Real Arm and Simulation](real-arm-and-screen-arm.md).

## SHUT DOWN

**SHUT DOWN** is at the top right of the main window.

1. Type the PIN.
2. The station says what it will switch off: the real arm, the camera
   computer and the room lights, and that the station then closes. Press
   **Yes**.

The windows show **SHUTTING DOWN**, with each part as it switches off,
then **GOODBYE**, and the station closes. It takes a minute or two.

Next time, opening the station switches the arm and the cameras back on by
itself.

## Switching the Computer Off { #switching-the-computer-off }

SHUT DOWN closes the station, but leaves the station computer on. To
switch it off, turn **switch 1** (OFF / ON), at the top left of the
control panel, off. The screens go dark, and the computer switches itself
off.

Switch 1 off also does SHUT DOWN's job if the station is still open: it
shuts the station down first, then switches the computer off. Rest the
arm first, as above: if it is standing, the screen asks before anything
switches off (see [Control Panel](control-panel.md#power)).

[Daily Startup](start-the-day.md#switching-on) switches it back on.

**Without the control panel:** click the top right corner of the screen,
then the power symbol, then **Power Off...**, and **Power Off** again.

## Power Off at the Wall { #power-off-at-the-wall }

Not needed, but recommended at the end of the day. Once the station
computer is off and the control panel has gone dark:

1. **Switch surge protector A off**, under the control station. It
   powers the control panel, and surge protector B, which powers the
   station computer, its screens and the speaker.
2. **Press the emergency stop** on the enclosure. It cuts the power to
   everything inside the enclosure.

Where each one is, and what it powers:
[Power and Network](../hardware/power-and-network.md). The next
morning, [Daily Startup](start-the-day.md#power-on-at-the-wall)
switches them back on first.

## Still-Busy Warning

If the arm or the cameras are in the middle of something, the station says
**Something is still busy** and lists what. You can choose:

**WAIT, THEN SHUT DOWN**
:   The station waits for each one to finish, then shuts it down. Nothing
    is cut short. Choose this one.

**FORCE SHUT DOWN**
:   Stops them and switches their power off now. Each computer is still
    asked to shut down first, but if it cannot, its power is cut anyway,
    which can damage it. Only if waiting does not work.

**Cancel**
:   Goes back to the station.

## COULD NOT SHUT DOWN

The station stays open, and offers **BACK TO THE STATION**, **FORCE SHUT
DOWN** or **CLOSE ANYWAY** (close it, and leave the rest as it is).
Press **BACK TO THE STATION** and try SHUT DOWN again. If it still fails,
see [Power Switches Icon](../maintain/power-switches.md).
