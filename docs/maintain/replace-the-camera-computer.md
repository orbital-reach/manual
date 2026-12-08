# Camera Computer Replacement

The four cameras in the enclosure's corners are run by the **camera
computer**, a Raspberry Pi 4 inside the enclosure. Its software is on a
small memory card (a **microSD card**) underneath it. Either the board or
the card can fail, and what you do depends on which:

| What failed | What you do | Internet needed |
|---|---|---|
| The board; the card is fine | [Old Card in a New Board](#old-card-in-a-new-board): the old card goes into a new board, and one program on the station computer sets it up | no |
| The card (or both) | [New Card](#new-card): a new card is written and prepared somewhere with internet, then brought back and set up the same way | yes, for about an hour |

If you cannot tell which failed, try the old card in a new board first: it
needs no internet. If the set-up program still cannot find the camera
computer, the card has failed too: make a new card for the new board.

!!! check "To check: drafted by Claude from the station's code and notes"
    Nobody has replaced the camera computer yet, and both programs on this
    page have only been tested against a pretend camera computer. Before a
    teacher relies on this page:

    - [ ] Run the program's check on the camera computer there now (the
          [Check-Only Run](#check-only-run)): every line should say OK but
          one WARN, about the router. Then run it once without `--check`,
          so the card keeps its network address itself
    - [ ] Where the camera computer sits, whether it is in a case, and
          how the case opens (photos)
    - [ ] Which of its USB sockets the cameras' hub goes into (photo)
    - [ ] Where the team keeps the camera computer's password (not on
          this public website)
    - [ ] Whether Raspberry Pi Imager's and Ubuntu's first-start screens
          ask what [New Card](#new-card) says they ask
    - [ ] The times on this page: they are guesses
    - [ ] Follow the page once, start to finish, and fix what differs

!!! danger "Buy the same model"
    **Raspberry Pi 4 Model B**, with 4 GB of memory or more (the one there
    now has 4 GB). Not a Raspberry Pi 5: its USB sockets are named
    differently, and the station would not find the cameras. If you buy a
    power supply too, get the **official Raspberry Pi USB-C power supply**
    (15 W): the camera computer has stopped by itself before when it was
    short of power.

## Camera Computer Connections

!!! photo "Photo needed: the camera computer, with each cord labelled"
    From above, so every socket shows.

| Socket on the camera computer | Cord | Other end |
|---|---|---|
| USB-C, the small power socket | its power supply | **Plug 1, CAMERAS** ([Power and Smart Plugs](../hardware/index.md#power-and-smart-plugs)) |
| The network socket, the large one | a network cable | the router |
| One USB socket (the photo shows which) | the USB cable from the **cameras' hub** | the hub. Its own power supply is on Plug 1 too, and the four cameras plug into the hub |
| The other USB sockets | nothing | keep them empty: anything plugged in there draws on the camera computer's power |

Its two small screen sockets (micro-HDMI) are for a screen, which only
preparing a new card needs.

!!! danger "Cords only with the power off"
    Plug and unplug the camera computer's cords and its card only while
    Plug 1 is OFF. Never pull its power while it is running.

## Powering Down

1. Press **SHUT DOWN** and follow [Daily Shutdown](../operate/end-the-day.md).
   It shuts the camera computer down safely, then switches its plug off.
2. Double-click **Power Switches** on the desktop and check the **CAMERAS**
   row says **PLUG OFF**. If it says **PLUG ON**, press its **TURN OFF**
   ([Power Switches Icon](power-switches.md)).

## Removing the Old Camera Computer

1. **Photograph it before you unplug anything**, from above, so each
   cord's socket shows.
2. **Label every cord with tape**: *POWER*, *NETWORK* and *CAMERA HUB*.
   The hub's cable must go back into the same USB socket.
3. Unplug its cords and lift it out.
4. **Take its card out**: it is in a slot on the underside, at the end
   opposite the USB sockets. Pull it straight out. Keep it in a small bag,
   labelled.

## Old Card in a New Board { #old-card-in-a-new-board }

You need: a new Raspberry Pi 4 Model B, and the camera computer's
password (see [Set-Up Program](#run-the-set-up-program)).

1. Push the old card into the new board's slot, contacts first and facing
   the board, until it stops.
2. Put the new board in the old one's case, if it had one, then go on to
   [Installing the Camera Computer](#installing-the-camera-computer).

## New Card { #new-card }

A new card is written with Ubuntu and prepared for the station somewhere
with internet: at home, at school, anywhere with Wi-Fi. A USB stick from
the station computer carries everything the camera computer needs to
know, so it needs nothing from the exhibit's network.

You need:

- a microSD card of **32 GB or more**, from a known brand
- a USB stick with 100 MB free
- the camera computer's board: a new one, or the old one if only its card
  failed
- its power supply, a screen with a micro-HDMI cable, a USB keyboard and
  a USB mouse
- a computer with internet and a card reader, to write the card

### Making the Stick (at the Exhibit)

1. Plug the USB stick into the station computer. Wait until it shows in
   the Files window.
2. Press **Ctrl+Alt+T**, paste this with **Ctrl+Shift+V**, and press
   **Enter** ([Terminal Commands](type-a-command.md)):

    ```bash
    ~/arm_ws/scripts/new_camera_pi_setup.py --stick
    ```

3. When it ends with **READY: eject the stick**, eject it with the arrow
   beside it in the Files window, and take it out.

### Writing the Card (Somewhere with Internet)

1. On a computer with internet, download **Raspberry Pi Imager** from
   <https://www.raspberrypi.com/software/> and open it.
2. Put the new card into the computer's card reader.
3. Choose:
    - the device: **Raspberry Pi 4**
    - the system: **Ubuntu Desktop 24.04 LTS (64-bit)**, under *Other
      general-purpose OS*, then *Ubuntu*
    - the storage: the new card. Check it is the card, not another drive:
      writing wipes it.
4. If Imager offers to apply your own settings (*OS customisation*), say
   **No**. Ubuntu asks for them itself at its first start.
5. Write the card and wait until Imager says it is finished. Take it out.

### First Start of the New Card

1. Push the card into the board's slot.
2. Plug in the screen (into the micro-HDMI socket next to the power
   socket), the keyboard and the mouse, then its power supply into a wall
   socket. It starts by itself: give it a few minutes.
3. Ubuntu asks a few questions. Answer:

    | It asks | Answer |
    |---|---|
    | language, keyboard, time zone | your own |
    | Wi-Fi | your Wi-Fi, so it has internet (or plug a network cable from a router with internet) |
    | your name | anything, for example *Orbital Reach* |
    | the computer's name | **orbitalreach** |
    | the username | **orbitalreach**, exactly: the station logs in with this name |
    | the password | the camera computer's password (see [Set-Up Program](#run-the-set-up-program)). Write it down where the team keeps passwords |

4. When the desktop appears, it is ready.

### Preparing the Card

1. Plug the USB stick into the camera computer. Wait until it shows in
   the Files window.
2. Press **Ctrl+Alt+T**. A terminal window opens.
3. Paste this command and press **Enter**. To copy it from here, open this
   page on the camera computer, in its web browser; or type it exactly.

    ```bash
    bash /media/$USER/*/arm-setup/camera_pi_prepare.sh
    ```

4. It asks for the password once. Nothing shows while you type: that is
   normal. Then it works through the rest of its nine steps by itself.
   **Leave the window open** until it says **DONE**: about an hour.
5. If it says **NOT DONE**, fix what it lists (the table below says how),
   then run the command again: it skips what is already done.
6. It asks *Switch this camera computer off now? [Y/n]*. Type **y**. Wait
   until its green light has stopped flashing, then unplug it.

| It says | Do this |
|---|---|
| *This board is "...". The station needs a Raspberry Pi 4 Model B.* | Use a Raspberry Pi 4 Model B. |
| *This card has ... The station needs Ubuntu 24.04* | Write the card again, with Ubuntu Desktop 24.04 (above). |
| *This card's user is "...". The station logs in as "orbitalreach"* | Write the card again, and type **orbitalreach** as the username. |
| *The card has ... GB free* | Use a card of 32 GB or more, and write it again. |
| *It does not reach the internet* | Join a Wi-Fi network with the menu at the top right of the screen, then run the command again. If it says an earlier run set its network cable for the exhibit, use Wi-Fi rather than the cable. |
| *sudo refused the password* | Type the password chosen at the first start. |
| *Ubuntu's updates failed* or *Installing ROS 2 or building the code failed* | Check the internet, then run the command again. |
| *The stick's folder is not complete* | Make the stick again on the station computer. |
| anything else | Call for help, and send the record file (below). |

It keeps a record of each run on the stick, in the folder
`arm-setup/logs`. If you ask for help, send that file.

Bring the camera computer and the stick back to the exhibit, and fit it:
[Installing the Camera Computer](#installing-the-camera-computer).

## Installing the Camera Computer { #installing-the-camera-computer }

1. Check Plug 1, **CAMERAS**, is **OFF** in Power Switches.
2. Put the camera computer where the old one was.
3. Plug its cords in by their labels: the hub's cable into the same USB
   socket as before, the network cable, and its power supply last
   ([Camera Computer Connections](#camera-computer-connections)). Leave
   no screen, keyboard or mouse on it.

## Powering On the Camera Computer

1. Check the **router** is on: the camera computer and the station
   computer talk through it.
2. Double-click **Power Switches** and press **TURN ON** on the **CAMERAS**
   row.
3. **Wait three minutes** for the camera computer to start.

## Set-Up Program { #run-the-set-up-program }

The station must be **closed** (it is, after SHUT DOWN).

1. On the station computer, press **Ctrl+Alt+T**. A terminal window opens.
2. Copy this command with the copy button at the top right of the box,
   paste it into the terminal with **Ctrl+Shift+V**, and press **Enter**.
   More: [Terminal Commands](type-a-command.md).

    ```bash
    ~/arm_ws/scripts/new_camera_pi_setup.py
    ```

3. It works through six steps, and says what it is doing at each. It asks
   up to three things, in an order that depends on the card. Type the
   answer and press **Enter**:

    | It asks | Type |
    |---|---|
    | *Set up the camera computer at 192.168.0.57 for the station? [Y/n]* (its number will differ; asked only of a camera computer the station has not met) | **y** |
    | *Password:* or *The camera computer asks for its password for this. Password:* | the camera computer's password. Nothing shows while you type: that is normal |
    | *Restart the camera computer now? [Y/n]* | **y**. It takes about three minutes |

4. At the end it says either **READY** or **NOT READY**, with a list of
   what to fix. Fix those (the table below says how), then run it again:
   it skips what is already done.

!!! check "To fill in"
    - [ ] Where the camera computer's password is kept. It is the password
          of its user `orbitalreach`: on a new card, the one chosen at its
          first start

Every line it prints starts with a mark:

| Mark | Means |
|---|---|
| **[ OK ]** | as it should be |
| **[FAIL]** | must be fixed before the station can use the camera computer |
| **[WARN]** | the cameras can be used; tell the team, for example that the camera computer was short of power |
| **[ -- ]** | worth knowing; nothing to do |

It keeps a record of each run. Its last line says where, in a folder called
`new_camera_pi_setup`. If you ask for help, send that file.

### What the Program Does

Nothing in the enclosure moves. It:

- finds the camera computer on the exhibit's network (a new board takes
  whatever address the router gives it),
- logs in to it, with its password if the station has not met it, and
  leaves the station computer's key there so the station never needs the
  password,
- gives it what the station needs: the fixed address the station looks
  for, the same network settings as the station computer, permission for
  the station to switch it off safely, and its camera program, started
  by itself at every start,
- makes the station computer trust it (the station refuses a camera
  computer it has not met),
- restarts it, to check it comes back at that address by itself,
- and checks it: its camera program is running, its power is enough, each
  camera is found in its own socket of the hub, and each camera's
  pictures reach the station computer.

### FAIL Results

| It says | Do this |
|---|---|
| *The station is still open* | Close it with **SHUT DOWN**, press **TURN ON** on the CAMERAS row in Power Switches, wait three minutes, then run the program again. |
| *This computer has no address on the camera computer's network* | The station computer's network is not set up as the station needs. Call for help. |
| *No camera computer found on the network* | Check: the CAMERAS plug is ON in Power Switches; its power supply is in its USB-C socket; its network cable goes into the router; it has had three minutes. Then answer **y** to *Search again?* |
| *A Raspberry Pi answers at ..., but not to SSH* | Its card has not been prepared: see [New Card](#new-card). |
| *Two camera computers are on the network* | The old one is still plugged in. Unplug its network cable, then run the program again. |
| *The password did not work three times* | Find the right password, then run the program again. |
| *Its system is ...* or *This card has no ... on it: it was not prepared* | The card was not prepared for the station: see [New Card](#new-card). |
| *The board is a ...* | The board is not a Raspberry Pi 4 Model B: see *Buy the same model*, above. |
| *The camera computer did not come back at 192.168.0.246* | In Power Switches, press **TURN OFF** on the CAMERAS row, then **TURN ON**, wait three minutes, and run the program again. |
| *Its camera service is not running* | Run the program again, and answer **y** to the restart. |
| *The cameras' hub is plugged into a different USB socket* | In Power Switches, **TURN OFF** the CAMERAS row. Move the hub's cable to the USB socket the photo in [Camera Computer Connections](#camera-computer-connections) shows (without the photo, try each socket in turn), **TURN ON**, wait three minutes, and run the [Check-Only Run](#check-only-run). |
| *Front-left corner camera: NOT FOUND in its socket* (or another camera) | That camera's cord is not in its own socket on the hub, or the hub's power is off. The line says where cameras were found instead. **TURN OFF** the CAMERAS row, swap the cords, **TURN ON**, wait three minutes, and check again. |
| *... camera: no pictures reached this computer* | Open the station and press **RESTART CAMERAS** once ([No Camera Picture](../fix/no-camera-picture.md)). If that camera still shows nothing, call for help. |

### Check-Only Run { #check-only-run }

This only looks, and works while the station is open. Use it after moving
a cord, or any day the cameras seem wrong. Press **Ctrl+Alt+T**, paste
this with **Ctrl+Shift+V**, and press **Enter**:

```bash
~/arm_ws/scripts/new_camera_pi_setup.py --check
```

## First Camera Check

1. Open the station.
2. The MISSION LOG should say **CAMERA COMPUTER CONNECTED**, then
   **(name) CAMERA ON** for each camera as it comes.
3. Look at the cameras window: the four corner cameras show pictures. A
   camera on STANDBY in the first few minutes is normal
   ([Cameras After Startup](../fix/no-camera-picture.md#cameras-after-startup)).

## Spare Card

A failed card means a trip somewhere with internet. A spare card saves
it, and is worth making once, if someone has an afternoon. Nobody has to.

1. Follow [New Card](#new-card) as far as *Preparing the Card*. It needs a
   Raspberry Pi 4 to prepare the card in: the camera computer itself
   will do, taken out for the afternoon. Put its own card back
   afterwards, and it works as before.
2. Keep the spare in a labelled bag beside the station computer.

When a card fails, the spare goes into the board, and the camera computer
is set up from [Installing the Camera
Computer](#installing-the-camera-computer) on, with no internet. The
set-up program says when the spare's copy of the station's code is older
than the station computer's. That matters only if the cameras' list has
changed in between: if a camera then shows no picture, call for help.

## Engineering Notes

The programs are `scripts/new_camera_pi_setup.py` (on the station
computer) and `scripts/camera_pi_prepare.sh` (copied onto the stick) in
the code. What each one changes, why the camera computer keeps its own
network address, and what is still unknown are in the engineering notes,
`docs/camera-pi-runbook.md` section 9.
