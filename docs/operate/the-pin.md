# Station PIN

Some of the station's buttons could hurt the arm or spoil a lesson if a
student pressed them, so they ask for a **PIN** first. Students never need
it.

!!! danger "Never write the PIN on this website"
    This manual is public. Keep the PIN with the exhibit's paperwork, not
    here.

**Getting the PIN:** it is in the exhibit's password list, a private page
on GitHub ([Lost Passwords](../fix/lost-passwords.md)). Keep it out of the
students' sight; if it is lost, see [Lost PIN](#lost-pin). A PIN is 4 letters or numbers; capitals do not matter.

## PIN-Protected Buttons

| Where | What |
|---|---|
| Main window | **SHUT DOWN** |
| CONTROLS | **TURN ARM OFF** (TURN ARM ON does not) |
| ARM VIEW | **SWITCH TO SIMULATION** (SWITCH TO REAL ARM does not) |
| ARM VIEW | changing the **TOOL** |
| ARM VIEW, ARM POSES | **SET HOME** and **SET REST POSE** |
| Mission list, Options | making, changing and deleting missions; objects and tags; music and lighting between missions; muting the music; the objects' sounds; the arm's stop on a hard hit; letting block code say typed words; clearing the Exploration Descent high scores |

## Changing the PIN

In the mission list, open **Options** and choose **Change the station
PIN...**. Write the new PIN down.

## Lost PIN { #lost-pin }

The station keeps the PIN in a form nobody can read back, so a lost PIN
cannot be looked up. Clear it instead, and choose a new one:

1. On the station computer, open a terminal: press **Ctrl+Alt+T** (see
   [Terminal Commands](../maintain/type-a-command.md)).
2. Paste this, and press **Enter**. It deletes the stored PIN, and
   prints nothing:

    ```bash
    rm ~/.config/arm_station/pin
    ```

3. Press any button that asks for the PIN. The station now says
   **CHOOSE A STATION PIN**: type a new PIN in **New PIN** and in **New
   PIN again**, and press **OK**.
4. Write the new PIN down.

The PIN keeps students away from these buttons. It is not a lock
against anyone who can use the station computer's keyboard.
