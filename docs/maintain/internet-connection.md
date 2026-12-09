# Internet Connection

The exhibit's own network has no internet, and running the exhibit never
needs any. A few jobs do, because they download something to the station
computer. For those, the station computer can join a phone's **hotspot**,
where the phone shares its mobile internet over Wi-Fi. The station computer
stays connected to the exhibit by its cables the whole time: the Wi-Fi
carries only the internet.

!!! warning "Not yet tried"
    These steps have not been followed by a teacher. If anything differs
    from this page, stop there, and see
    [Getting Help](../fix/index.md#when-to-call-for-help).

## Jobs That Need Internet

| Job | Where |
|---|---|
| Bringing the station computer's copy of this manual up to date | [Refreshing the Manual's Copy](#refreshing-the-manual), below |
| Taking a change to the exhibit's code onto the station computer | [Updating the Station's Code](#updating-the-code), below |
| Adding a new station kit to the password list from the station computer itself, without a USB stick | [Station Kit](replace-the-station-computer.md#station-kit), step 6 |
| Installing a new disk in the station computer, or preparing a new card for the camera computer | their own pages. They download much more: somewhere with Wi-Fi, such as a school, is better than a phone |

## Joining a Phone's Hotspot

1. On the phone, turn on its hotspot. On an iPhone: **Settings**, then
   **Personal Hotspot**, then **Allow Others to Join**. On an Android
   phone: open **Settings** and search for **hotspot**. The phone shows
   the hotspot's name and password.
2. On the station computer, click the top right corner of the screen, then
   the arrow beside **Wi-Fi**, then the phone's name in the list.
3. Type the hotspot's password, and click **Connect**.
4. Check it: open **Firefox** and go to <https://github.com>. If the page
   opens, the station computer has internet.

If there is no **Wi-Fi** in that corner, check that the small USB Wi-Fi
adapter is in one of the station computer's USB sockets
([Station Computer Replacement](replace-the-station-computer.md) shows
which plugs where).

**If a download stops part way**, paste its command again. On one day the
station computer's Wi-Fi dropped 14 times in under 20 minutes, and why was
not found.

## Refreshing the Manual's Copy { #refreshing-the-manual }

The station computer keeps its own copy of this manual
([Offline Copy](../read-offline.md)), and it does not change when the
website does. To bring it up to date, join a hotspot as above. Then open a
terminal ([Terminal Commands](type-a-command.md)), paste this, and press
**Enter**:

```bash
cd ~/arm_manual && git pull && scripts/install-offline.sh --build
```

Wait for the new line ending in **$**. It has worked when the lines just
above it say **built** and then **fetched the PDF**. The next time the manual is opened, from its
icon or from the station's **Options** menu, it shows the new copy.

| It says | What happened | Do this |
|---|---|---|
| **Could not resolve host: github.com** | The station computer has no internet | Join the hotspot again, then paste the command again |
| **could not fetch the PDF** | The copy was built, but the one-file PDF was not downloaded | Paste the command again once the internet works. The rest of the copy is up to date |
| anything else | | [Getting Help](../fix/index.md#when-to-call-for-help) |

## Updating the Station's Code { #updating-the-code }

The station's programs come from the exhibit's code on GitHub,
<https://github.com/orbital-reach/code>. When someone has changed the
code there, the station computer takes the change like this. It needs no
GitHub account: the code is public. This updates the station computer
only, not the camera computer or the control panel computer.

1. **Close the station**, as in
   [Station Restart](restart-the-station.md#restart-with-shut-down),
   steps 1 and 2: rest the arm, then **SHUT DOWN**, or switch 2 off on
   the control panel. Leave it closed until step 5.
2. **Join a phone's hotspot**, as above.
3. **Download the new code.** Open a terminal, paste this, and press
   **Enter**:

    ```bash
    cd ~/arm_ws && git log -1 --format='Before: %h, %cd' --date=short && git pull --ff-only && git log -1 --format='Now: %h, %cd' --date=short
    ```

    Its first line says **Before:**, then a code of letters and numbers,
    then a date. **Write that line down**: it is how to go back. It has
    worked when its last line says **Now:**, with a later date.
    **Already up to date.** means there was nothing new.

4. **Build it.** Paste this, and press **Enter**:

    ```bash
    source /opt/ros/jazzy/setup.bash && python3 ~/arm_ws/scripts/install_sync.py ~/arm_ws
    ```

    Wait for the new line ending in **$**. It has worked when the line
    above it says **built in**, then a number of seconds. If it prints
    nothing, there was nothing to build.

5. **Open the station** (switch 2 on, or **Arm Station** on the desktop),
   and check it as on [Daily Startup](../operate/start-the-day.md).
6. **Turn the hotspot off** on the phone.

| It says | What happened | Do this |
|---|---|---|
| **Could not resolve host: github.com** | The station computer has no internet | Join the hotspot again, then step 3 again |
| **Not possible to fast-forward** | The station computer has changes of its own that GitHub does not have. Nothing was changed | Open the station again: it runs the code it had. Then see [Getting Help](../fix/index.md#when-to-call-for-help) |
| **Your local changes to the following files would be overwritten** | A file of the code was changed on the station computer itself. Nothing was changed | The same |
| **the build FAILED** | The new code did not build | [Going Back to the Code Before](#going-back), below |
| anything else | | [Getting Help](../fix/index.md#when-to-call-for-help) |

### Going Back to the Code Before { #going-back }

If the new code does not build, or the station does not start or works
wrongly after an update, put back the code it had. Close the station
(step 1 above), paste this, change `1a2b3c4` to the code from the
**Before:** line you wrote down, and press **Enter**:

```bash
cd ~/arm_ws && git reset --hard 1a2b3c4
```

It has worked when it says **HEAD is now at**, then that code. Then do
steps 4 and 5 above. The next update brings the newer code back.

## Leaving the Hotspot

Turn the hotspot off on the phone. Nothing on the station computer needs
to change: the exhibit keeps working on its cables. The station computer
remembers the hotspot, and joins it again by itself whenever it is on
nearby.
