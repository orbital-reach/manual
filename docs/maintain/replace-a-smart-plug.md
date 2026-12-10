# Smart Plug Replacement

Three **smart plugs** let the station switch parts of the exhibit on and
off: the camera computer, the arm, and the room lights. Each plug is
**paired** with the station computer, which is how the station finds it
and switches it. A new plug has to be paired in the old one's place, and
one program on the station computer does that. It needs no internet.

**About 15 minutes.** You need: the new plug, its **pairing code** (11
digits, printed on the plug or its box, beside its QR code), and the
station computer.

!!! warning "Not yet tried with a real plug"
    Nobody has replaced a smart plug with this page yet, and its program
    has only been tried against a pretend one. The times on this page are
    estimates. If anything differs from this page, stop there, and see
    [Getting Help](../fix/index.md#when-to-call-for-help).

!!! danger "Buy the same model"
    A **Linkind Matter smart plug**, the model the exhibit has. **Matter**
    is the smart-home standard the station uses to talk to the plugs:
    another plug that says **Matter** on its box, and joins Wi-Fi, may
    work. Keep
    its box: its pairing code is printed there too.

## Which Plug Is Which

The three plugs are on the surge protector in the bottom of the enclosure.

| Plug | Switches | After a power cut |
|---|---|---|
| **CAMERAS** | the camera computer, and the cameras' USB hub | comes back **on** by itself |
| **REAL ARM** | the arm, its USB strip, and the magnet's power supply | stays **off** |
| **ROOM LIGHTS** | the room lights' 24 V supply, the lights board, and the cooling fans | stays **off** |

More: [Power and Smart Plugs](../hardware/index.md#power-and-smart-plugs).
The program sets the new plug to do the same after a power cut.

## Before You Start

1. **Take a photo of the new plug's pairing code** and QR code, and write
   the code in the exhibit's password list. **Without the code, a plug
   can never be paired again.**
2. Press **SHUT DOWN** and follow [Daily Shutdown](../operate/end-the-day.md).
3. Check the small **USB Bluetooth adapter** is in one of the station
   computer's USB sockets: pairing uses it.

## Pairing the New Plug { #pair-the-new-plug }

1. On the station computer, press **Ctrl+Alt+T**. A terminal window opens.
2. Copy this command with the copy button at the top right of the box,
   paste it into the terminal with **Ctrl+Shift+V**, and press **Enter**.
   More: [Terminal Commands](type-a-command.md).

    ```bash
    ~/arm_ws/scripts/new_plug_setup.py
    ```

3. It checks the station computer, then asks which plug is being
   replaced: type its number.
4. It tells you to swap the plugs. Unplug the old plug, plug what was in
   it into the new one, and plug the new one into the old one's place. **A
   plug can be paired only for a few minutes after it gets power**, so go
   straight on.
5. It asks for the pairing code: type the 11 digits (with or without the
   dashes) and press **Enter**. Pairing takes about a minute.
6. At the end it says **READY** or **NOT READY**, with a list of what to
   fix (the table below says how).
7. **Make a new station kit**: the old one does not know the new plug.
   See [Station Kit](replace-the-station-computer.md#station-kit).

It asks only these. If the station computer does not have the exhibit's
Wi-Fi name and password stored (it should), it also asks for them: they are
in the exhibit's password list.

| It says | Do this |
|---|---|
| *The station is still open* | Close it with **SHUT DOWN**, then run the program again. |
| *This computer has no Bluetooth* | Plug the USB Bluetooth adapter into a USB socket, then run the program again. |
| *chip-tool ... is not installed*, or *The certificates pairing needs are missing* | The station computer was set up without its kit. Call for help. |
| *The plug did not pair* | Unplug the new plug, wait 10 seconds, plug it in again, and run the program again at once. A plug that was used before, anywhere, must be reset first: its instructions say how. |
| *Could not set what it does after a power cut* | Run the program again. |
| *... plug: did not answer* | Check the plug is in its socket and its light is on, then run the [Check-Only Run](#check-only-run). |

It keeps a record of each run in a folder called `new_plug_setup`; its
last line says where. If you ask for help, send that file.

## Check-Only Run { #check-only-run }

This reads every plug and changes nothing. The station must be closed.
Press **Ctrl+Alt+T**, paste this with **Ctrl+Shift+V**, and press
**Enter**:

```bash
~/arm_ws/scripts/new_plug_setup.py --check
```

Each plug should say it **answers**, and whether it is ON or OFF.

## First Test

1. Open the station as every day ([Daily Startup](../operate/start-the-day.md)):
   it switches the plugs on as it opens.
2. Double-check with the **Power Switches** icon once the station is
   closed again: every row should say **PLUG ON** or **PLUG OFF**, not
   **PLUG: NO ANSWER** ([Power Switches Icon](power-switches.md)).

## Engineering Notes

The program is `scripts/new_plug_setup.py` in the code. How the plugs are
paired, and what is still unknown, are in the engineering notes,
`docs/remote-power.md` section 16.
