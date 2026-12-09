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

## Leaving the Hotspot

Turn the hotspot off on the phone. Nothing on the station computer needs
to change: the exhibit keeps working on its cables. The station computer
remembers the hotspot, and joins it again by itself whenever it is on
nearby.
