# Control Panel Computer Replacement

The control panel has its own small computer inside it, a **Raspberry Pi
3 Model B+**. Its program reads every button, stick, switch and slider,
sends the readings to the station computer over its network cable, and
wakes the station computer with switch 1. Its software is on a small memory card (a **microSD card**)
underneath it. Either the board or the card can fail:

| What failed | What you do | Internet needed |
|---|---|---|
| The board; the card is fine | [Old Card in a New Board](#old-card-in-a-new-board): the old card goes into a new board, and a check on the station computer | no |
| The card (or both) | [New Card](#new-card): a new card is written on any computer with internet, then set up from the station computer | only to write the card |

If you cannot tell which failed, try the old card in a new board first.
The panel's card has moved to a new board before, and worked as it was.

!!! warning "Not yet tried on a real panel"
    Nobody has replaced the panel's computer with this page yet, and its
    set-up program has only been tried against a pretend one. If
    anything differs from this page, stop there, and see
    [Getting Help](../fix/index.md#when-to-call-for-help).

!!! danger "Buy the same model"
    **Raspberry Pi 3 Model B+**. The panel's wiring is made for its 40-pin
    header. Another Raspberry Pi with the same header may work; the set-up
    program warns if it is not a 3 Model B+.

## Panel Computer Connections

![The panel's computer, a Raspberry Pi 3 Model B+, from above: the 40-pin header along one long edge, with the panel's wires to the red breakout board; the network socket at one end, to the station computer's own socket, not the router; four USB sockets above it; micro-USB power on the other long edge, from surge protector A; and the card in a slot underneath, at the other end](images/panel-computer.svg)

| Socket on the panel's computer | Cord | Other end |
|---|---|---|
| Micro-USB, the power socket | its 5 V power supply | surge protector A, under the control station ([Control Station](../hardware/power-and-network.md#control-station)) |
| The network socket | a network cable | the **station computer's own network socket**, not the router |
| The 40-pin header | the panel's wires, through the red breakout board | the panel's boards: [Raspberry Pi Pins](../hardware/control-panel-wiring.md#raspberry-pi-pins) lists every pin |

!!! danger "Wires only with the power off"
    Move the panel's wires and the card only with the power off: switch 1
    at OFF, the panel dark, and surge protector A switched off, as in
    [Powering Down](#powering-down).

## Powering Down

1. Press **SHUT DOWN** and follow [Daily Shutdown](../operate/end-the-day.md).
2. Turn **switch 1** off, and wait for the panel to go dark.
3. Switch **surge protector A** off, under the control station. It
   powers both of the panel's supplies, and the station computer through
   surge protector B ([Switch 1 and Panel Power](../operate/control-panel.md#power)).

## Removing the Old Panel Computer

1. Open the panel.
2. **Photograph the computer and its header before you move anything**,
   close enough that each wire's pin can be read.
3. Unplug its network cable and its power cable, and lift the wires (or
   the ribbon cable) off its header as one, keeping their order.
4. **Take its card out**: it is in a slot on the underside, at the end
   opposite the USB sockets. Pull it straight out, and keep it in a small
   bag, labelled.

## Old Card in a New Board { #old-card-in-a-new-board }

1. Push the old card into the new board's slot, contacts first and facing
   the board, until it stops.
2. Put the new board where the old one was. Put the wires back on the
   same pins, from the photo ([Raspberry Pi Pins](../hardware/control-panel-wiring.md#raspberry-pi-pins)
   lists each), then its network cable and its power cable.
3. Close the panel, switch surge protector A on, and turn switch 1 on.
4. Run the [Check-Only Run](#check-only-run) on the station computer. It
   should end **READY**.

## New Card { #new-card }

You need: a microSD card of **16 GB or more**, a computer with internet
and a card reader, and the panel computer's password (see
[Set-Up Program](#run-the-set-up-program)).

1. On the computer with internet, open **Raspberry Pi Imager**
   (<https://www.raspberrypi.com/software/>, the same program as for the
   camera computer's card).
2. Choose:
    - the device: **Raspberry Pi 3**
    - the system: **Raspberry Pi OS (32-bit)**
    - the storage: the new card. Check it is the card: writing wipes it.
3. When Imager offers your own settings (*OS customisation*), say **Edit
   settings**, and set:

    | Setting | Value |
    |---|---|
    | hostname | **raspberrypi** |
    | username | **pi**, exactly: the station logs in with this name |
    | password | the panel computer's password |
    | Services, *Enable SSH* | on, with *Use password authentication* |

    Leave the wireless network empty: the panel has no Wi-Fi to use.
4. Write the card, put it into the panel's computer, close the panel,
   switch surge protector A on, and turn switch 1 on. Give it two minutes.
5. Run the [Set-Up Program](#run-the-set-up-program) on the station
   computer.

## Set-Up Program { #run-the-set-up-program }

The station must be **closed**, and the panel switched on (its master
switch, and switch 1).

1. On the station computer, press **Ctrl+Alt+T**. A terminal window opens.
2. Copy this command with the copy button at the top right of the box,
   paste it into the terminal with **Ctrl+Shift+V**, and press **Enter**.
   More: [Terminal Commands](type-a-command.md).

    ```bash
    ~/arm_ws/scripts/new_panel_pi_setup.py
    ```

3. It works through six steps. It asks two things. Type the answer and
   press **Enter**:

    | It asks | Type |
    |---|---|
    | *The control panel's computer's password:* | the panel computer's password. Nothing shows while you type: that is normal |
    | *Restart the control panel's computer now? [Y/n]* | **y**. It takes about two minutes |

4. At the end it says either **READY** or **NOT READY**, with a list of
   what to fix. Fix those (the table below says how), then run it again:
   it skips what is already done.

**The panel computer's password** is the password of its user `pi`. On a
new card, it is the one you set in Imager: write it in the exhibit's
password list. For the old card, it is in the exhibit's password list ([Lost Passwords](../fix/lost-passwords.md) if it is lost). It
is not on this public website.

Every line it prints starts with a mark: **[ OK ]** as it should be,
**[FAIL]** must be fixed, **[WARN]** the panel works, but something is
worth looking into ([Getting Help](../fix/index.md#when-to-call-for-help)),
**[ -- ]** worth knowing. It keeps a record of each run in a folder called
`new_panel_pi_setup`; its last line says where.

### What the Program Does

Nothing in the enclosure moves. It finds the panel's computer on its
cable, logs in with its password, and puts on it what the panel needs:
the panel's program, started by itself at every start and set to wake
this station computer; the settings for the panel's sliders; and its
fixed network address. Then it restarts it, and checks the panel's
readings reach the station computer.

### FAIL Results

| It says | Do this |
|---|---|
| *The station is still open* | Close it with **SHUT DOWN**, then run the program again. |
| *This computer's port for the control panel is not set up* | Run the station computer's set-up program first: [Station Computer Replacement](replace-the-station-computer.md#run-the-set-up-program). |
| *The control panel's computer was not found* | Check: switch 1 is on, and the panel's two supplies are plugged into surge protector A; its network cable goes into the station computer's own network socket; it has had two minutes; a new card was written with SSH on (above). Then run the program again. |
| *The password did not work three times* | Find the right password, then run the program again. |
| *... not a Raspberry Pi* | Use a Raspberry Pi 3 Model B+. |
| *Its system lacks Python's GPIO or I2C module* | The card's system is missing two parts the panel needs. Call for help: it needs the internet once. |
| *It did not come back at 192.168.0.73* | Unplug both of the panel's supplies from surge protector A, wait ten seconds, plug them back in, wait two minutes, and run the program again. |
| *The panel program answers on port 9200, but sends no readings*, or *does not answer* | Run the program again, and answer **y** to the restart. If it says so again, call for help. |

### Check-Only Run { #check-only-run }

This only looks. The panel must be switched on. Press **Ctrl+Alt+T**,
paste this with **Ctrl+Shift+V**, and press **Enter**:

```bash
~/arm_ws/scripts/new_panel_pi_setup.py --check
```

It asks for the panel computer's password once.

## First Panel Test

1. Turn **switch 1** off: the station computer switches off, and the panel
   goes dark. Turn it on: the station computer starts, and the screens
   show **STANDBY** ([Switch 1 and Panel Power](../operate/control-panel.md#power)).
2. Turn **switch 2** on: the station opens.
3. Try a stick, a button and a slider on the arm on the screen.

## Engineering Notes

The program is `scripts/new_panel_pi_setup.py` in the code. What it puts
on the panel's computer is in the engineering notes,
`docs/control-panel.md` section 26.
