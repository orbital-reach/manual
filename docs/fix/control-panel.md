# Control Panel Problems

The control panel has its own small computer inside it, the **control
panel computer**. It reads every switch, button, stick and slider, drives
the panel's lights and displays, and talks to the station computer over a
network cable. When switch 1 is turned on, it also starts the station
computer.

Two power supplies feed the panel, and both plug into **surge protector
A**, under the control station:

- a **5 V** supply for the control panel computer, which also powers the
  displays
- a **12 V** supply for the panel's lights only

See [Control Station](../hardware/power-and-network.md#control-station).

The arm can be flown without the panel, from the on-screen controls or
the game controller: see [Arm Controls](../operate/control-the-arm.md). If
the panel cannot be fixed now, use those instead.

## Switch 1, the Key { #switch-1 }

Whatever is wrong, check this first. **Switch 1**, at the top left of the
panel, is a key switch. Turn the key toward the **green dot** for ON, and
toward the **red dot** for OFF. At OFF the panel is dark and does nothing,
because OFF is how the panel is switched off.

After turning it to ON, give it a few minutes. The control panel computer
starts first, and then it starts the station computer. Once the control
panel computer is running, its displays show dashes (`----`) until the
station computer is up. The station computer's screens then show
**STANDBY**. If that takes more than a few minutes, find what
the panel shows in the table below.

## Panel Symptoms { #what-the-panel-shows }

| What you see | What is wrong | Section |
|---|---|---|
| Nothing at all with switch 1 at ON: no light, blank displays, and the controls do nothing | the control panel computer is not running | [Whole Panel Dark](#panel-dark) |
| The displays show `----` and stay that way | the control panel computer is running, but cannot reach the station computer | [Dashes on the Displays](#dashes) |
| The controls work and the displays show the time, but none of the panel's lights come on | the lights' 12 V supply | [Panel Lights Dark](#lights-dark) |
| **CONTROL PANEL DISCONNECTED** in the MISSION LOG | the station stopped hearing the panel | look at the panel: dark is [Whole Panel Dark](#panel-dark), dashes are [Dashes on the Displays](#dashes) |
| One switch, button, stick or slider does nothing | that part, or the mode it is in | [Unresponsive Parts](#unresponsive-parts) |

## Whole Panel Dark { #panel-dark }

With switch 1 at ON for a few minutes, the panel shows nothing: no light,
no number, no dashes. The control panel computer is not running, so the
panel cannot start the station computer either.

1. **Check switch 1 is at ON**, toward the green dot.
2. **Check the power under the control station.** Surge protector A must
   be plugged into the wall and switched on, and both of the panel's
   supplies must be plugged into it. See
   [Control Station](../hardware/power-and-network.md#control-station).
3. **Turn switch 1 to OFF, wait ten seconds, and turn it back to ON.**
   Give it a few minutes.
4. **Open the panel and look at the control panel computer** without
   touching any wire. It is a small green board (a Raspberry Pi), drawn
   in [Panel Computer Connections](../maintain/replace-the-panel-computer.md#panel-computer-connections).
   Find the **small red light** on the board, which is on while the
   computer has power.
    - **The red light is off:** the computer has no power. Check its
      power cord is pushed fully into the micro-USB socket on its long
      edge. Then check that the cord's 5 V supply, at the other end, is
      plugged into surge protector A.
    - **The red light is on:** it has power, but its program is not
      running. Unplug
      both of the panel's supplies from surge protector A, wait ten
      seconds, and plug them back in. Then give it a few minutes.
5. **If it stays dark**, the control panel computer or its memory card
   may have failed: see
   [Control Panel Computer Replacement](../maintain/replace-the-panel-computer.md).

Until then, start the station without the panel: press the station
computer's own power button, as in
[Computer Stays Off](computer-and-screens.md#computer-stays-off). Then
use the on-screen controls or the game controller.

## Dashes on the Displays { #dashes }

The displays show dashes (`----`) for more than a few minutes after
switch 1 is turned on. The control panel computer is running, but it
cannot reach the station computer.

1. **Check the station computer is on.** If its screens stay dark, see
   [Computer Stays Off](computer-and-screens.md#computer-stays-off).
2. **Check the network cable between the panel and the station
   computer.** At the station computer, it goes into the computer's own
   network socket, not the USB network adapter that goes to the router
   (see [Control Station](../hardware/power-and-network.md#control-station)).
   Unplug it and push it back in until it clicks. Inside the panel, do the
   same at the control panel computer's network socket.
3. **Restart the station computer.** Rest the real arm first if it is
   standing, and press **SHUT DOWN** if the station is open. Then click
   the top right corner of the screen, then the power symbol, then
   **Restart...**, and **Restart** again.

## Panel Lights Dark { #lights-dark }

The panel's controls work, the arm moves, and the displays show the
time, but none of the panel's lights come on. The lights have their own 12 V
supply, which nothing else on the panel uses.

1. **Check the 12 V supply is plugged into surge protector A**, and that
   the round barrel-jack connector between its cord and the panel's 12 V
   cord is pushed fully together.
2. **Power the panel down before opening it.** Rest the real arm (**GO
   REST**, 12), turn switch 1 to OFF, and wait for the panel to go dark. Then switch surge
   protector A off.
3. **Open the panel**, and check two things:
    - **The 12 V cord's green connector**, the screw terminal where the
      cord ends inside the panel: push it in firmly, and check that both
      its wires are held tight.
    - **The glass fuse** on the output board, which the 12 V passes
      through (see [Panel Power](../hardware/control-panel-wiring.md#panel-power)).
      If the thin wire inside it is broken, or the glass is blackened,
      the fuse has blown. Replace it with the same kind: **3 A
      slow-blow, 5 x 20 mm**, as the builders' schematic gives it. The
      rating is also printed on one of its metal ends.
4. **Close the panel**, switch surge protector A on, and turn switch 1 to
   ON.

If a new fuse blows as well, something in the lights' wiring is shorted.
Leave the 12 V supply unplugged, and use the panel without its lights. The
screen shows lights A to E under **Startup switches**, by the names given in
[Lights A-E](../operate/control-panel.md#lights-a-e).

## Unresponsive Parts { #unresponsive-parts }

When one switch, button, stick or slider on the panel does nothing:

1. **Check the mode.** A button that stays dark when pressed does nothing
   in that mode (see [Panel Basics](../operate/control-panel.md#panel-basics)).
   With switch 6, INPUT, off, the panel works the screen, not the arm.
2. **Check that THE SCREEN IS IN CHARGE is not ticked**, under **Startup
   switches** on the screen. When it is ticked, the station ignores the
   panel's switches 3-6, sticks and buttons: only switches 1 and 2, and
   HELP, still work. See [SYSTEMS](../operate/control-panel.md#systems).
3. **Try the same thing on the screen**, or on the game controller. The
   [Control Panel](../operate/control-panel.md) page gives the screen's
   name for each part, in brackets.

If it works on the screen but not from the panel, the panel's part or its
wiring may be faulty. Carry on with the screen or the game controller, and
tell whoever looks after the station which part it is, by its number on
the [Control Panel](../operate/control-panel.md#index) page. Replacing a
part: [Control Panel Part Replacement](../maintain/replace-panel-parts.md).

Which pin each part is on, and the programs that check them all:
[Control Panel Wiring](../hardware/control-panel-wiring.md).
