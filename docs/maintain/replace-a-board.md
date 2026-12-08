# Lights and Flashlight Board Replacement

The exhibit has two small circuit boards, each an **ESP32**, each running
a program of the station's:

- **The lights board** drives the room's LED strips, and joins the
  exhibit's Wi-Fi.
- **The flashlight board** rides on the arm's USB strip, and drives the
  flashlight on the arm's end and the magnet, and reads the door.

A new board is plugged into the station computer, which writes its
program onto it. Then it goes where the old one was, with the old one's
wires. No internet is needed.

**About an hour.** You need: the new board, a USB cable that carries data
(some carry only power), the station computer, and whatever holds the
board's wires (a small screwdriver for screw terminals).

!!! warning "Not yet tried with a real board"
    Nobody has replaced a board with this page yet, and its program has
    only been tried against a pretend one. The times on this page are
    estimates. If anything differs from this page, stop and ask the team: see
    [Getting Help](../fix/index.md#when-to-call-for-help).

!!! danger "Buy the same model"
    An **ESP32 DevKit V1, 30 pins (ESP32-WROOM-32)**. Its pins have to
    match the old board's, wire for wire.

## Board Wiring

Each board's wires are drawn on its own page. Photograph the old board's
wires before you move any.

| Board | Its wiring |
|---|---|
| The lights board | [Room Lights Wiring](../hardware/room-lights-wiring.md) |
| The flashlight board | [Flashlight Board Wiring](../hardware/flashlight-board-wiring.md) |

!!! danger "Wires only with the power off"
    Move a board's wires only with its plug OFF: ROOM LIGHTS for the
    lights board, REAL ARM for the flashlight board.

## Powering Down

1. Press **SHUT DOWN** and follow [Daily Shutdown](../operate/end-the-day.md).
2. Double-click **Power Switches** on the desktop, and check the board's
   plug says **PLUG OFF**: **ROOM LIGHTS** for the lights board, **REAL
   ARM** for the flashlight board ([Power Switches Icon](power-switches.md)).

## Removing the Old Board

1. **Photograph the board and its wires** from above, close enough to
   read each wire's pin.
2. **Label each wire with tape**, with the pin it was on.
3. Take the wires off, and unplug its USB cable.

## Writing the Program { #write-the-program }

Write the program before wiring the new board: a bare board is safest.

1. Plug the **new board** into a USB socket of the station computer, with
   the data cable. Unplug any other board from it.
2. Press **Ctrl+Alt+T**. A terminal window opens.
3. Copy this command with the copy button at the top right of the box,
   paste it into the terminal with **Ctrl+Shift+V**, and press **Enter**.
   More: [Terminal Commands](type-a-command.md).

    ```bash
    ~/arm_ws/scripts/new_board_setup.py
    ```

4. It asks which board is new: type **1** for the lights board, **2** for
   the flashlight board. Then it asks you to press **Enter** once the board
   is plugged in.
5. It may ask for the **station computer's password** (*[sudo] password
   for orbitalreach:*), once, to let it use the USB port. It is on the
   exhibit's password sheet. Nothing shows while you type.
6. Writing the program takes a few minutes. At the end it says **READY**
   or **NOT READY**, with a list of what to fix (the table below says how).
   - For the **lights board**, it also finds the board's address on the
     Wi-Fi, gives it to the station, and checks the board answers.
   - For the **flashlight board**, it checks the board answers.

| It says | Do this |
|---|---|
| *The station is still open* | Close it with **SHUT DOWN**, then run the program again. |
| *The board tools are not installed* | The station computer was set up without them. Call for help. |
| *The lights board's settings ... are not on this computer* | The station computer was set up without its kit. Call for help. |
| *No board was found on the USB* | Try another USB cable (it must carry data) or another socket, then run the program again. |
| *... USB serial devices are plugged in* | Unplug every other board from the station computer, then run the program again. |
| *Writing its program failed* | Check the cable and the socket, then run the program again. |
| *The board did not say its address* | The lights board did not join the Wi-Fi. Check the router is on, then run the program again. |
| *The lights board did not answer ... as the station needs*, or *The board did not answer as the flashlight board should* | Run the program again. If it says so again, call for help. |

It keeps a record of each run in a folder called `new_board_setup`; its
last line says where. If you ask for help, send that file.

## Installing the New Board

1. Unplug the new board from the station computer.
2. Wire it as the old one was, from your photo and the board's wiring page
   (above), and put it in the old one's place.
3. **The lights board** gets its own power back. **The flashlight board**
   plugs back into the arm's USB strip, in the socket the old one used.

The flashlight board also holds the calibration of the arm's motion
sensor, which a new board starts without. The station works without it.

## Check-Only Run { #check-only-run }

This checks the tools and the lights board, and changes nothing. Press
**Ctrl+Alt+T**, paste this with **Ctrl+Shift+V**, and press **Enter**:

```bash
~/arm_ws/scripts/new_board_setup.py --check
```

## First Test

1. Open the station as every day ([Daily Startup](../operate/start-the-day.md)).
2. **The lights board:** the room lights come on as the station opens.
   Try a lighting change ([Room Lighting](../operate/room-lighting.md)).
3. **The flashlight board:** press **SWITCH TO REAL ARM**. The MISSION LOG
   should say **FLASHLIGHT CONNECTED**, and the door's message as it
   stands. Try the flashlight slider.

## Engineering Notes

The program is `scripts/new_board_setup.py` in the code, and the tools it
uses are installed by `scripts/install_board_tools.sh`. The notes: the
lights board, `docs/led-strips/README.md` ("Replacing the lights board");
the flashlight board, `docs/flashlight.md` section 13.
