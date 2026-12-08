# Arm Power Problems

The arm's power cord is plugged into a **smart plug**: a plug the station
switches on and off over the network. The arm has its own small computer
inside it, which takes about two minutes to start.

!!! check "To check"
    - [ ] Where the arm's smart plug is, and what its light shows (photo)

## Power Messages

These show in the CONTROLS line (open CONTROLS with **▲** to see it), and as
**ARM POWER DID NOT WORK** in the MISSION LOG.

| It says | What to do |
|---|---|
| *Could not switch the arm: its power switch is not answering.* | The smart plug did not answer. Check that the emergency stop is released, the plug is plugged in, and the enclosure's surge protector is switched on (see [Power Distribution](../hardware/power-and-network.md#power-distribution)), then try again. Just after the emergency stop is released, the plug cannot answer until the router has started, about a minute: see [Router Starting Up](messages.md#router-starting-up). |
| *The arm did not start up. Ask a grown-up.* | First check whether the arm is floppy: see [Floppy Arm](arm-is-floppy.md). Otherwise [restart the station](../maintain/restart-the-station.md). |
| *The arm is on, but the station could not connect to it. Ask a grown-up.* | [Station Restart](../maintain/restart-the-station.md). |
| *Could not switch the arm off: its computer is not answering. It may still be starting.* | Wait two minutes, then try again. Nothing was switched off. |
| *Could not switch the arm off: its computer would not shut down.* | Nothing was switched off. Call for help. |
| *Could not start the arm with that tool.* | Check the **TOOL** chosen matches what is on the arm, then [restart the station](../maintain/restart-the-station.md). |

**SWITCH TO REAL ARM stays grey**: the line under it says why, for
example *The real arm is switching on. This takes about two minutes.*
Wait for it.

## Power Switches Icon { #power-switches }

When the station is closed or will not respond, the arm's plug can still
be switched on and off from the **Power Switches** icon on the desktop:
see [Power Switches Icon](../maintain/power-switches.md).
