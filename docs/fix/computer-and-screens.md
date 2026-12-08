# Station Computer and Screens

The station computer runs the station program on its two monitors.
Normally the control panel starts all of it: **switch 1** wakes the
computer, and its screens show a loading screen that says **STANDBY**;
then **switch 2**, MONITORS, opens the station program (see
[Control Panel](../operate/control-panel.md#power)). When the panel does
not, each step can be done by hand.

!!! check "To check: drafted by Claude from the project's notes"
    - [ ] Photos: the station computer's power button, each monitor's,
          and the two surge protectors under the control station
    - [ ] Whether the surge protectors have their own on/off switches, and
          what their lights show when on
    - [ ] Where the station's terminal window is while its windows are
          up (for [Station Restart](../maintain/restart-the-station.md#station-frozen))

## Computer Stays Off { #computer-stays-off }

Switch 1 is on, but the computer does not start, and the screens stay
dark.

1. **Check the power under the control station.** Two surge protectors
   there power it: **surge protector A**, plugged into the wall socket,
   and **surge protector B**, plugged into A. The station computer, its
   monitors and the speaker are on B; the control panel is on A. Check
   that each is plugged in and switched on. See
   [Control Station](../hardware/power-and-network.md#control-station).
2. **Check the control panel's master switch**, on the side of the
   panel. Without it the panel has no power, and switch 1 cannot wake the
   computer.
3. **Press the station computer's own power button.** It starts, and
   logs in by itself. With switch 1 on and the panel working, its screens
   then show **STANDBY**, as when switch 1 starts it. If they show the
   plain desktop instead, double-click **Arm Station** to open the
   station.
4. If its screens stay dark, see [Dark Screens](#dark-screens).
5. If they stay on STANDBY, see [Station Not Opening](#station-not-opening).

A computer started by its own button is safe from the panel: the panel
switches it off only when someone turns switch 1 off.

If its own button does not start it either, the computer or its disk may
have failed: see [Station Computer Replacement](../maintain/replace-the-station-computer.md).

## Dark Screens { #dark-screens }

The computer is on, but a monitor stays dark. This can happen when the
computer was started by its own button.

Press the monitor's own power button to switch it off, then press it
again to switch it on. Do the same for the other monitor if it is dark
too.

## Station Not Opening { #station-not-opening }

**STANDBY** (*Waiting for program start*) on the screens means the
computer is up and waiting for switch 2. Turn **switch 2**, MONITORS, on.
The screens then say **PLEASE WAIT** (*Loading Program...*), and the two
station windows open.

If switch 2 is on and the screens still say STANDBY, open the station by
hand:

1. **Click anywhere on the loading screen.** It moves behind the other
   windows, and the desktop shows.
2. **Double-click Arm Station** on the desktop, as in
   [Daily Startup](../operate/start-the-day.md#opening-the-station).

The loading screen goes away by itself once the station is up.

**A terminal window that says *The station did not start*** means the
station tried and stopped, and the lines above that message say why. Take
a photo of the window, press **Enter** to close it, and try the
**Arm Station** icon once more. If it stops again,
[call for help](index.md#when-to-call-for-help) and send the photo.
