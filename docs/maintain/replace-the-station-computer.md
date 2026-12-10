# Station Computer Replacement

The **station computer** is the PC under the control station that runs
everything students see: the station's two windows, the 3D view of the
arm, and the programs that move it. Everything it knows is on its
**disk**: its programs, its settings, the missions teachers have made, and
the keys that let it switch the smart plugs and talk to the other
computers. Either the computer or its disk can fail, and what you do
depends on which:

| What failed | What you do | Internet needed |
|---|---|---|
| The computer; its disk is fine | [Old Disk in a New Computer](#old-disk-in-a-new-computer): the old disk goes into a new computer, and one program sets it up | no |
| The disk (or both) | [New Disk](#new-disk): Ubuntu is installed on a new disk, the station is restored from its **kit** somewhere with internet, then set up the same way | yes, for one to two hours |

If you cannot tell which failed, try the old disk in a new computer first.
If the new computer does not start from it, the disk has failed too: use
[New Disk](#new-disk).

**A new disk needs the station's kit**: a file, made on the working
station computer, that carries its settings, missions and keys. See
[Station Kit](#station-kit) for making it. Without a kit, a new disk can
still be set up, but the smart plugs must be paired again and the missions
teachers made are lost: call for help.

!!! warning "Not yet tried on a real station computer"
    Nobody has replaced the station computer yet, and both programs on
    this page have only been tried against a pretend one. The times
    on this page are estimates. If anything differs from this page,
    stop there, and see
    [Getting Help](../fix/index.md#when-to-call-for-help).

!!! danger "Buy a computer like it"
    Best: another **Dell OptiPlex 5060** (refurbished ones are sold).
    Otherwise a desktop PC with an **Intel processor**, **16 GB of memory**
    or more, **two DisplayPort sockets** for the two monitors, its **own
    network socket**, and **blue USB 3 sockets**. No separate graphics
    card is needed.

## Station Computer Connections { #station-computer-connections }

![How to tell the station computer's sockets apart, by shape: two DisplayPort sockets, each with one lower corner cut off, to the two monitors; its own network socket, to the control panel's computer, not the router; the USB network adapter, in a blue USB socket, to the router; the other USB sockets, to the keyboard, mouse, game controller and the Bluetooth and Wi-Fi adapters; the round audio socket, to the speaker; and power, to surge protector B](images/station-computer-sockets.svg)

| Socket on the station computer | Cord | Other end |
|---|---|---|
| Power | its power cable | surge protector B, under the control station ([Control Station](../hardware/power-and-network.md#control-station)) |
| Two DisplayPort sockets | one cable each | the two monitors |
| Its own network socket | a network cable | the **control panel's computer**, inside the panel |
| A blue USB socket | the **USB network adapter**; a network cable goes into the adapter | the **router** |
| Other USB sockets | the keyboard, the mouse, the game controller, and the small USB Bluetooth and Wi-Fi adapters | |
| The audio socket | the speaker's audio cable | the speaker |

The two network cables must not swap: the router's goes into the USB
adapter, and the control panel's into the computer's own socket. The
set-up program sets each up for its own cable.

!!! danger "Cords only with the power off"
    Plug and unplug the station computer's cords and its disk only while
    it is switched off.

## Powering Down

1. Press **SHUT DOWN** and follow [Daily Shutdown](../operate/end-the-day.md).
2. Switch the station computer off with **switch 1** on the control panel
   ([Switching the Computer Off](../operate/end-the-day.md#switching-the-computer-off)).
3. Unplug its power cable.

## Removing the Old Station Computer

1. **Photograph the back of it before you unplug anything.**
2. **Label every cord with tape** with what it is (*MONITOR 1*,
   *MONITOR 2*, *ROUTER*, *PANEL*, *SPEAKER*, and so on). The USB network
   adapter moves to the new computer with its cable.
3. Unplug its cords and take it out.
4. **For an old disk in a new computer:** open its case and take its disk
   out. Dell's service manual for the OptiPlex 5060 shows how.

## Old Disk in a New Computer { #old-disk-in-a-new-computer }

You need: a new computer (see *Buy a computer like it*, above), and the
control panel computer's password (see [Set-Up Program](#run-the-set-up-program)).

1. Fit the old disk in the new computer, as Dell's service manual (or the
   new computer's) shows.
2. Plug its cords in by their labels
   ([Station Computer Connections](#station-computer-connections)).
3. Switch it on, and go into its setup screen to set what switch 1 needs:
   [Setup Screen Settings](#setup-screen-settings).
4. It starts from the old disk and logs in by itself. Then run the
   [Set-Up Program](#run-the-set-up-program).

## New Disk { #new-disk }

Ubuntu is installed on the new disk, and the station is restored onto it
from its kit, somewhere with internet: at school, or anywhere with Wi-Fi.
Then it comes back to the exhibit.

You need:

- the new disk, fitted in the station computer (or a new computer)
- a USB stick of 8 GB or more, for Ubuntu's installer: it is wiped
- a computer with internet, to make the installer stick
- the [station's kit](#station-kit) and its passphrase: the kit is under
  the exhibit's password list's **Releases**, and the passphrase is in
  the list ([Lost Passwords](../fix/lost-passwords.md) if it is lost)
- a GitHub account that can open the password list: the organization's
  own, or one given the list
  ([GitHub Access](github-access.md#organization-account))
- the station computer's password, from the same list, or a new one:
  write it in the list
- the keyboard, mouse and a monitor on the station computer, and internet
  for it: its Wi-Fi, or a network cable from a router with internet

### Making Ubuntu's Installer Stick (Somewhere with Internet)

1. On a computer with internet, download **Ubuntu Desktop 24.04 LTS**
   from <https://ubuntu.com/download/desktop>. It is one large file
   ending in `.iso`.
2. Download and open **Raspberry Pi Imager** from
   <https://www.raspberrypi.com/software/> (the same program as for the
   camera computer's card).
3. Choose:
    - the device: **No filtering**
    - the system: **Use custom**, then the `.iso` file
    - the storage: the USB stick. Check it is the stick: writing wipes it.
4. Write it, and wait until Imager says it is finished.

### Installing Ubuntu

1. Plug the installer stick into the station computer and switch it on.
   As the Dell logo shows, press **F12** a few times, and choose the USB
   stick from the list.
2. Choose **Install Ubuntu**, and answer:

    | It asks | Answer |
    |---|---|
    | language, keyboard, time zone | your own |
    | the internet | your Wi-Fi, or a network cable from a router with internet |
    | how to install | **Interactive installation**, then **Default selection** |
    | third-party software | leave both boxes empty |
    | where to install | **Erase disk and install Ubuntu**. This wipes the disk: be sure it is the new one |
    | your name | anything, for example *Orbital Reach* |
    | the computer's name | **orbitalreach-station** |
    | the username | **orbitalreach**, exactly: the kit is for this name |
    | the password | the station computer's password. Write it in the exhibit's password list |

3. When it says it is finished, take the stick out and restart. Log in
   with the password.

### Restoring the Station from Its Kit { #restoring-the-station }

1. Connect to the internet (the Wi-Fi menu at the top right of the
   screen), if it did not stay connected.
2. Download the station's kit: in the web browser, sign in to GitHub,
   open <https://github.com/orbital-reach/passwords/releases>, and under
   the newest release's **Assets**, press the file named like
   `station-kit-2026-12-08-1530.gpg`. It goes into the **Downloads**
   folder.
3. Press **Ctrl+Alt+T**. A terminal window opens.
4. Paste this command with **Ctrl+Shift+V** and press **Enter**. To copy
   it from here, open this page on the station computer, in its web
   browser ([Terminal Commands](type-a-command.md)).

    ```bash
    cd ~/Downloads && gpg --decrypt "$(ls -t station-kit-*.gpg | head -n 1)" | tar -xz && bash station-kit/station_restore.sh
    ```

5. A box asks for the **kit's passphrase**: type it and press **Enter**.
   Then the terminal asks for the **station computer's password**:
   nothing shows while you type, which is normal.
6. It works through eight steps by itself. **Leave it running** until it
   says **DONE**: one to two hours.
7. If it says **NOT DONE**, fix what it lists (the table below says how),
   then paste the same command again: it skips what is already done.
8. When it is DONE, it deletes the unlocked copy of the kit, and asks
   *Switch this computer off now? [Y/n]*. Type **y**.

| It says | Do this |
|---|---|
| *gpg: decryption failed: Bad session key* | The passphrase was wrong. Paste the command again, and type it carefully. |
| *This computer is ..., not a PC (x86_64)* | The station needs a PC: see *Buy a computer like it*, above. |
| *This computer has ... The station needs Ubuntu 24.04* | Install Ubuntu Desktop 24.04 again (above). |
| *This computer's user is "...", and the kit's is "orbitalreach"* | Install Ubuntu again, and type **orbitalreach** as the username. |
| *The disk has ... GB free* | Use a disk of 120 GB or more. |
| *It does not reach the internet* | Join a Wi-Fi network with the menu at the top right of the screen, then paste the command again. |
| *sudo refused the password* | Type the password chosen when Ubuntu was installed. |
| *Ubuntu's updates failed*, or *Installing ROS 2 or building the code failed* | Check the internet, then paste the command again. |
| *The kit's folder is not complete* | Download the kit again. |
| anything else | Call for help, and send the record file (below). |

It keeps a record of each run, in the folder
`.local/share/arm_station/station_restore` of the station computer's home
folder. If you ask for help, send that file.

Bring the station computer back to the exhibit, plug it in
([Station Computer Connections](#station-computer-connections)), set its
[setup screen](#setup-screen-settings), and run the
[Set-Up Program](#run-the-set-up-program).

## Setup Screen Settings { #setup-screen-settings }

Switch 1 on the control panel wakes the station computer over its
network cable. For that, the computer's own setup screen (its BIOS) must
allow it. Switch it on and, as the Dell logo shows, press **F2** a few
times. Then:

| Setting | Set it to |
|---|---|
| *Power Management*, *Wake on LAN/WLAN* | **LAN Only** |
| *Power Management*, *Deep Sleep Control* | **Disabled** |

Then **Apply**, and **Exit**.

These settings have not been read on the station computer there now, and
nobody has seen switch 1 wake it from off. If switch 1 does not start it,
press the computer's own power button.

## Set-Up Program { #run-the-set-up-program }

The station must be **closed**: if it opened by itself, press **SHUT
DOWN**, then switch the control panel's **switch 1** back on if it is off.

1. On the station computer, press **Ctrl+Alt+T**. A terminal window opens.
2. Copy this command with the copy button at the top right of the box,
   paste it into the terminal with **Ctrl+Shift+V**, and press **Enter**.

    ```bash
    ~/arm_ws/scripts/new_station_setup.py
    ```

3. It works through six steps, and says what it is doing at each. It may
   ask three things. Type the answer and press **Enter**:

    | It asks | Type |
    |---|---|
    | *The control panel's computer asks for its password. Password:* | the control panel computer's password. Nothing shows while you type |
    | *Tell the control panel's computer to wake this one (..., not ...)? [Y/n]* | **y** |
    | *[sudo] password for orbitalreach:* | the station computer's password, so it logs in by itself |

4. At the end it says either **READY** or **NOT READY**, with a list of
   what to fix. Fix those (the table below says how), then run it again:
   it skips what is already done.

**The control panel computer's password** is the password of its user
`pi`. It is in the exhibit's password list ([Lost Passwords](../fix/lost-passwords.md) if it is lost). It is not on this public
website.

Every line it prints starts with a mark:

| Mark | Means |
|---|---|
| **[ OK ]** | as it should be |
| **[FAIL]** | must be fixed before the station can run on this computer |
| **[WARN]** | the station can run, but something is worth looking into: [Getting Help](../fix/index.md#when-to-call-for-help) |
| **[ -- ]** | worth knowing; nothing to do |

It keeps a record of each run. Its last line says where, in a folder called
`new_station_setup`. If you ask for help, send that file.

### What the Program Does

Nothing in the enclosure moves. It:

- checks the station's programs and settings are on this computer,
- sets up its two network ports, one for the router's cable and one for
  the control panel's,
- tells the control panel's computer this computer's network address, so
  switch 1 can wake it,
- puts back the station's and Power Switches' icons, and the automatic
  login that switch 1 needs,
- reads the three smart plugs,
- and checks it can reach the camera computer and the arm.

### FAIL Results

| It says | Do this |
|---|---|
| *The station is still open* | Close it with **SHUT DOWN**, then run the program again. |
| *The station's code is here but not built*, or *Its ROS settings ... are missing* | This disk was not restored: see [New Disk](#new-disk). |
| *No USB network adapter is plugged in* | Plug the USB network adapter into a blue USB socket, with the router's cable in it, then run the program again. |
| *2 USB network adapters are plugged in* | Unplug all but the one with the router's cable, then run the program again. |
| *This computer has no built-in network port* | This computer cannot take the control panel's cable: see *Buy a computer like it*, above. |
| *Could not set profile ...* | Call for help, and send the record file. |
| *The control panel wakes ..., not this computer* | Run the program without `--check`, and answer **y**. |
| *It does not log in by itself* | Run the program without `--check`. |
| *chip-tool, which switches the plugs, is not installed* | This disk was not restored: see [New Disk](#new-disk). |
| *... plug: did not answer* | Check the plug is in its socket and its light is on. If this computer was not restored from the kit, the plugs must be paired again: call for help. |

Two WARN lines to act on:

| It says | Do this |
|---|---|
| *The control panel's computer did not answer* | Check the control panel is switched on (switch 1 at ON, and the panel not dark: see [Control Panel Problems](../fix/control-panel.md)), and its cable is in the station computer's own network socket. Then run the program again. |
| *The camera computer did not take this computer's login* (or *The arm*) | If this computer was not restored from the kit: [Camera Computer Replacement](replace-the-camera-computer.md#run-the-set-up-program) or [Arm Replacement](replace-the-arm.md#run-the-set-up-program), set-up program. |

### Check-Only Run { #check-only-run }

This only looks, and works while the station is open. Press
**Ctrl+Alt+T**, paste this with **Ctrl+Shift+V**, and press **Enter**:

```bash
~/arm_ws/scripts/new_station_setup.py --check
```

## First Flight Test

1. Turn **switch 1** off, and wait for the station computer to switch off.
   Turn it on again: the station computer should start, and the screens
   show **STANDBY** ([Switch 1 and Panel Power](../operate/control-panel.md#power)).
2. Open the station as every day ([Daily Startup](../operate/start-the-day.md)).
3. Look at the cameras window: the cameras show pictures.
4. Press **SWITCH TO REAL ARM**, and try a short drive, as in
   [Arm Replacement](replace-the-arm.md)'s first flight test.
5. Open a mission teachers made before: it should be there, as it was.

## Station Kit { #station-kit }

The kit is one file, made on the working station computer, that holds
what a new disk needs and cannot download: the station's settings, the
missions, objects and music teachers have made, the smart plugs' pairing,
and the keys the other computers know it by. It is locked with a
passphrase.

**When it is used:** only when the station computer's disk fails, to set
up a new one: [New Disk](#new-disk), then
[Restoring the Station from Its Kit](#restoring-the-station). A failed
computer with a working disk does not need it
([Old Disk in a New Computer](#old-disk-in-a-new-computer)). Until then
it just waits under the password list's **Releases**, and making a new one
from time to time keeps it up to date.

!!! danger "The kit is a key"
    Whoever has the kit and its passphrase can switch the exhibit's smart
    plugs and log in to its arm. Keep the kit only in the exhibit's
    password list's **Releases**, and its passphrase only in the list. Never put
    the kit on this website, or send it by email.

**When to make one:** once, as soon as the station works; and again after
changes worth keeping, such as new missions. Each new kit replaces the
last.

1. Press **SHUT DOWN**, so no mission is half saved.
2. Plug a USB stick into the station computer, and wait until it shows in
   the Files window.
3. Press **Ctrl+Alt+T**, paste this with **Ctrl+Shift+V**, and press
   **Enter**:

    ```bash
    ~/arm_ws/scripts/new_station_setup.py --kit
    ```

4. It asks for a passphrase. Type the **same passphrase as the last
   kit** (it is in the exhibit's password list), twice. For the first
   kit, or if the list cannot be opened, just press **Enter**: it makes
   one and shows it. Write it in the list, exactly.
5. When it says **READY**, eject the stick with the arrow beside it in the
   Files window.
6. On a computer with internet, add the kit to the password list's
   **Releases**, signed in with the organization's own account, or with
   one given **Write** on the passwords repository
   ([GitHub Access](github-access.md#organization-account)).
    1. Open <https://github.com/orbital-reach/passwords/releases>, signed
       in, and press **Draft a new release** (for the first kit, **Create
       a new release**).
    2. Press **Choose a tag**, type the kit's name without `.gpg`, such as
       `station-kit-2026-12-08-1530`, and press **Create new tag**. Type
       the same name under **Release title**.
    3. Drag the kit file from the stick into the box for files, under the
       description, and wait until it has finished uploading.
    4. Press **Publish release**.
    5. Back on the Releases page, beside the older kit, press the bin
       button (**Delete**), then **Delete this release**.
7. Delete the kit from the stick.

## Engineering Notes

The programs are `scripts/new_station_setup.py` (on the station computer)
and `scripts/station_restore.sh` (inside the kit) in the code. What each
one carries and changes is in the engineering notes,
`docs/station-computer-replacement.md`.
