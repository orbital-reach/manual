# Station Restart

Several MISSION LOG messages tell the students to "ask a grown-up to
restart the station". It is also the thing to try when the cameras, the
lights, the arm or anything else stops working and its own page has not
helped. Start with the first way below. Go on to the next only if it does
not work.

## Restart with SHUT DOWN { #restart-with-shut-down }

About **5 minutes**.

1. **Rest the arm, if you can.** If the real arm is being controlled and
   still moves, open **ARM POSES** and press **GO TO REST POSE**. Wait for
   it to stop.
2. **Press SHUT DOWN** (top right of the main window), type the PIN, and
   press **Yes**. Wait for **GOODBYE**. See
   [Daily Shutdown](../operate/end-the-day.md). On the control panel,
   turning **switch 2**, MONITORS, off does the same: wait for the loading
   screen to come back.
3. **Open it again**: turn switch 2 back on, or double-click **Arm
   Station**, and follow [Daily Startup](../operate/start-the-day.md).

!!! danger "If the arm will not move to rest"
    SHUT DOWN switches the arm off where it is, and if it is standing up it
    may fall and damage itself. Ask for help before you shut down.

## Frozen Station: Ctrl+C { #station-frozen }

When the station does not respond and SHUT DOWN does nothing, close it
from its terminal window. The station opens in a terminal window, behind
its own windows.

1. Find the station's terminal window, and click in it.
2. Press **Ctrl+C**. After a few seconds the station's windows close,
   and then the terminal window.
3. Open the station again: double-click **Arm Station**, or turn switch
   2 off, wait a few seconds, and turn it back on.

Unlike SHUT DOWN, **Ctrl+C leaves the arm, the camera computer and the
room lights switched on**, and the next opening finds them already on.

## Full Power Cycle: Emergency Stop { #emergency-stop }

The last thing to try. The **emergency stop** on the enclosure cuts the
power to everything inside it: the arm, the camera computer, the room
lights and the enclosure's network. The station computer and the control
panel are not behind it, and stay on.

!!! danger "The arm falls if it is standing"
    Without power the arm goes limp. If it will still move, rest it first
    with **GO TO REST POSE**.

1. **Rest the arm**, if you can.
2. **Press the emergency stop.** Everything in the enclosure goes off.
3. **Release it.** The enclosure's network takes about a minute to come
   back, and the camera computer switches itself back on. The arm and
   the room lights stay off.
4. **Press RESTART EVERYTHING.** The station shows **THE POWER WAS CUT**
   across the top of both windows, and may show it only once the network
   is back. Press **RESTART EVERYTHING** in it, then **Yes**: the station
   switches the arm and the room lights back on.
5. **Connect the real arm again.** The arm comes back with the controls
   moving the arm **on the screen**: press **SWITCH TO REAL ARM** to fly
   it, as in [Daily Startup](../operate/start-the-day.md#connecting-the-real-arm).

The MISSION LOG says **THE POWER IS BACK** once everything answers
again. If THE POWER WAS CUT never shows, restart the station with SHUT
DOWN (above): opening it switches the arm and the lights back on too.

**Nothing in the enclosure comes back?** Its power also goes through a
surge protector of its own, in the bottom of the enclosure, between the
emergency stop and the smart plugs. Check that it is plugged in and
switched on. See
[Power Distribution](../hardware/power-and-network.md#power-distribution).

!!! check "To check: drafted by Claude from the station's code and notes"
    - [ ] Run the emergency stop steps once: THE POWER WAS CUT and
          RESTART EVERYTHING have never been through a real power cut
    - [ ] How long the enclosure's network takes to come back ("about a
          minute" was not timed)
    - [ ] Where the station's terminal window is, and a photo of it
    - [ ] What a teacher can safely do when the arm cannot be rested
