# Replace the arm

The arm's motors can wear out. When they do, a new arm is bought and swapped
in, and everything else moves across from the old one: its printed end with
the camera and the flashlight, the tools, the USB strip and its cameras.
Then one program on the station computer sets up the new arm's software.
It needs no internet: it talks to the arm over the trailer's own network.

**About two hours.** You need: the new arm, the station [PIN](../operate/the-pin.md),
the new arm's password (below), a roll of masking tape and a pen, and
whatever opens the arm's base bolts and the plate's screws.

!!! check "To check: drafted by Claude from the station's code and notes"
    Nobody has replaced the arm yet, and the set-up program has only been
    tested against a pretend arm. Before a teacher relies on this page:

    - [ ] Run the program's check on the arm there now (step 5's
          `--check`), with the station closed: every line should say OK
    - [ ] What holds the arm's base down, and what tool opens it
    - [ ] Where the team keeps the new arm's password (not on this
          public website)
    - [ ] Follow the page once, start to finish, and fix what differs

!!! danger "Buy the same model"
    **myCobot 280 JN**, by Elephant Robotics: the one with the Jetson Nano
    computer in its base. The station knows no other arm. The other myCobot
    280s (M5, Pi, and the rest) look the same but have a different computer,
    and the station cannot use them.

## 1. Rest the arm and switch everything off

1. Open **ARM POSES** in the ARM VIEW and press **GO TO REST POSE**. Wait
   for the arm to stop. (A worn-out arm may not get there: then skip this.)
2. Press **SHUT DOWN** and follow [End the day](../operate/end-the-day.md).
3. Double-click **Power Switches** on the desktop and check the **REAL
   ARM** row says **PLUG OFF**
   ([Power Switches](arm-wont-switch-on.md#power-switches)).

## 2. Mark everything, then take the old arm out

The floor of the enclosure lifts off in two halves, once everything on it
has been taken off. The arm's base and its cords are underneath.

1. **Photograph everything before you unplug anything**: the arm's base
   from all sides, the USB strip, and the arm's end from above and from
   the side.
2. **Label every cord with tape**, with a number, and write the same number
   beside the socket it came out of. The two cameras matter most: each
   must go back in its own socket on the USB strip, and the strip in its
   own socket on the arm. See [The arm's cords](../hardware/arm-cords.md).
3. **Mark where the arm stands.** Put tape on the floor along two sides of
   the arm's base, and an arrow showing which way it faces.

    !!! warning "The new arm goes in exactly the same place, facing the same way"
        The station's invisible walls are measured from the arm's base. An
        arm moved or turned would be kept to walls that are not where the
        real ones are.

4. Unplug the arm's cords.
5. **Take the printed end off whole**, with the tool on it: see
   [The arm's printed end](../hardware/arm-end.md#take-it-off). Put it
   somewhere safe with its screws.
6. Undo the base and lift the old arm out.

## 3. Put the new arm in

1. Stand it on the marks, facing the arrow, and fix the base down as the
   old one was.
2. **Push the arm's own power button in and leave it in.** The smart plug
   switches the arm on and off; the button never does.
3. Put the printed end on: [The arm's printed end](../hardware/arm-end.md#put-it-on).
4. Plug the cords back in by their labels: [The arm's cords](../hardware/arm-cords.md).
5. Leave the floor off until step 5 says everything is found, in case a
   cord needs moving.

!!! danger "Cords only with the power off"
    Plug and unplug the arm's cords only while its plug is OFF.

## 4. Switch the new arm on

1. Check the **router** is on: the arm and the station computer talk
   through it.
2. Double-click **Power Switches** and press **TURN ON** on the **REAL ARM**
   row.
3. **Wait two minutes** for the arm's computer to start. Its own screen,
   if one is plugged in, shows a desktop when it is ready.

## 5. Run the set-up program

The station must be **closed** (it is, after SHUT DOWN).

1. On the station computer, press **Ctrl+Alt+T**. A terminal window opens.
2. Copy this command with the copy button at the top right of the box,
   paste it into the terminal with **Ctrl+Shift+V**, and press **Enter**.
   (New to the terminal? [Type a command in the terminal](type-a-command.md).)

    ```bash
    ~/arm_ws/scripts/new_arm_setup.py
    ```

3. It works through six steps, and says what it is doing at each. It asks
   three things. Type the answer and press **Enter**:

    | It asks | Type |
    |---|---|
    | *Set up the arm at 192.168.0.57 for the station? [Y/n]* (its number will differ) | **y** |
    | *Password:* | the new arm's password. Nothing shows while you type: that is normal |
    | *Restart the arm now? Nothing on it moves. [Y/n]* | **y**. It takes about three minutes |

4. At the end it says either **READY** or **NOT READY**, with a list of what
   to fix. Fix those (the table below says how), then run it again: it
   skips what is already done.

!!! check "To fill in"
    - [ ] Where the new arm's password is kept. It is the password of the
          arm's user `er`, from Elephant Robotics' instructions that come
          with the arm

Every line it prints starts with a mark:

| Mark | Means |
|---|---|
| **[ OK ]** | as it should be |
| **[FAIL]** | must be fixed before the station can use the arm |
| **[WARN]** | the arm can be used; tell the team, for example that the new arm's software is a different version from the old one's |
| **[ -- ]** | worth knowing; nothing to do |

It keeps a record of each run. Its last line says where, in a folder called
`new_arm_setup`. If you ask for help, send that file.

### What it does

Nothing on the arm moves. It:

- finds the new arm on the trailer's network (a new arm takes whatever
  address the router gives it),
- logs in to it once with its password, and leaves the station computer's
  key there so the station never needs the password,
- gives the arm the fixed address the station looks for, and lets the
  station switch the arm's computer off safely at SHUT DOWN,
- makes the station computer trust the new arm (it refuses an arm it has
  not met),
- restarts the arm, to check it comes back at that address by itself,
- and checks the arm: its motors answer, its software is what the station
  expects, and the cameras, the flashlight's board and the lidar are found
  on the USB strip.

### If it says FAIL

| It says | Do this |
|---|---|
| *The station is still open* | Close it with **SHUT DOWN**, then run the program again. |
| *This computer has no address on the arm's network* | The station computer's network is not set up as the station needs. Call for help. |
| *No new arm found on the network* | Check: the REAL ARM plug is ON in Power Switches; the arm's power button is pushed in; its network cable goes into the router; it has had two minutes. Then answer **y** to *Search again?* |
| *Two arms are on the network* | The old arm is still plugged in. Unplug its network cable, then run the program again. |
| *That password did not work* | Type it again, carefully. After three tries the program stops: find the right password and run it again. |
| *The arm did not come back at 192.168.50.2* | In Power Switches, TURN OFF the REAL ARM, wait 10 seconds, TURN ON, wait two minutes, and run the program again. |
| *Wrist camera: NOT FOUND in its socket* (or *Overhead camera*) | That camera's cord is not in its own socket on the USB strip. The line says where cameras were found instead. Switch the arm off, swap the cords, switch on, and check again (below). |
| *Flashlight and door board: NOT FOUND* | Its USB cord is not in the strip, or not pushed fully in. |
| *The motors did not answer* | See whether the arm is stiff or floppy: [The arm is floppy](arm-is-floppy.md). |
| *Elephant's relay program ... is not on this arm* | The new arm's software is not the version the station knows. Call for help, and send the record file. |

### Check again, without changing anything

This only looks. Use it after moving a cord, or any day the arm seems
wrong. The station must be closed. Press **Ctrl+Alt+T**, paste this with
**Ctrl+Shift+V**, and press **Enter**:

```bash
~/arm_ws/scripts/new_arm_setup.py --check
```

## 6. The first flight

1. Put the floor back.
2. Open the station. Check **TOOL** names the tool on the arm.
3. Press **SWITCH TO REAL ARM**. The MISSION LOG should say **REAL ARM
   ON**, **FLASHLIGHT CONNECTED** and **THE DOOR IS SHUT** (with the door
   shut).
4. Look at the cameras window: the wrist and overhead cameras show
   pictures.
5. **Keep a hand near STOP** and press **GO HOME**, then **GO TO REST
   POSE**. Watch the arm's end and its plate the whole way.

    !!! warning "A new arm's home may be a little off"
        Home and rest are saved as joint angles. A new arm should go to
        nearly the same places as the old one did, but nobody has measured
        how nearly. If the plate comes close to the arm or the floor, press
        **STOP**, move the arm somewhere safe, and set home and rest again
        ([Set a new home or rest pose](../operate/change-the-tool.md#set-a-new-home-or-rest-pose)).

6. Try **Open** and **Close** for a gripper, the flashlight slider, and a
   short drive.

## For the engineers

The program is `scripts/new_arm_setup.py` in the code. What it changes on
the arm, how to undo each change, and what it cannot carry across (the old
arm's measured motor settings) are in the engineering notes,
`docs/mycobot-hardware.md` section 15.
