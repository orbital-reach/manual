# Block Coding

Students can drive the arm with a program made of blocks, the way Scratch
works. The blocks are in **TurboWarp**, a Scratch editor that runs on the
station computer without the internet. A block program only ever moves
the **arm on the screen**, never the real arm.

!!! check "To check: draft written by Claude from the station's code"
    Nobody has yet followed this page on the station computer. Before
    teachers use it:

    - [ ] Check TurboWarp is installed on the station computer (pressing
          **BLOCK CODE** opens it; if it is missing, the station says so)
    - [ ] Press **BLOCK CODE**, run the starter program with the green
          flag, and stop it with the red stop sign
    - [ ] Press **BLOCK CODE** while the real arm is in use, and check it
          switches to the simulation after the PIN
    - [ ] Check the pictures match the station's screen: they were made
          from the station's own code, not taken on it, and TurboWarp's
          from version 1.17.1 (the station had 1.17.0 when last checked)
    - [ ] Check TurboWarp's **File** menu on the station says **Save
          as...**, as in the picture under Saving Student Programs

## Starting Block Code

1. Press **BLOCK CODE**, at the top of the main window's right-hand side,
   just left of **SHUT DOWN**.

    ![The main window, with BLOCK CODE ringed at its top right, beside SHUT DOWN](images/block-code-button.png){ .framed }

2. If the real arm is in use, the station first asks for the PIN to switch
   to the arm on the screen, as **SWITCH TO SIMULATION** does. Then the
   button reads **STARTING BLOCK CODE** for a moment.
3. The button changes to **STOP BLOCK CODE**, the MISSION LOG says
   **BLOCK CODE ON**, and the cameras window changes to **SIMULATION**.

    ![The main window with block code on: the button reads STOP BLOCK CODE, and the MISSION LOG's newest line is BLOCK CODE ON](images/block-code-on.png){ .framed }

4. TurboWarp opens on a project called **Robot arm**. The arm's blocks are
   at the bottom of the list on the left, in five coloured groups, and the
   picture on the right shows the arm.

    ![TurboWarp on the Robot arm project: the green flag and stop sign ringed at the top, the Arm, Tool, Things, World and Mission groups ringed at the left, the starter program ringed in the middle, and the arm drawn on the right](images/turbowarp-editor.png){ .framed }

## Running a Program

- Click the **green flag** to run a program. The starter project already
  has a short one under the green flag, with a note beside it.
- The MISSION LOG says **PROGRAM CONNECTED** once the program can move the
  arm. The on-screen controls move as the program drives.
- Each block waits until it is finished before the next one starts.
- A block that cannot finish (the arm cannot reach there, or it would go
  past the invisible walls) stops the program. Why shows for a few seconds
  over the arm's picture, or in a speech bubble if the program is on a
  sprite.

## Stopping a Program

Any of these stops the program at once:

- the **red stop sign** in TurboWarp
- **STOP** on the station
- **STOP BLOCK CODE**
- closing TurboWarp

**STOP BLOCK CODE** leaves TurboWarp open, so nothing a student made is
lost; the arm just stops listening to it.

## Saving Student Programs

The **Robot arm** project is put back as it was every time TurboWarp is
opened, so every class starts from the same one. To keep a program, use
TurboWarp's **File**, then **Save as...**, with a different name. Not
**Save to Robot arm.sb3**: that file is put back the next time TurboWarp
opens. **File**, then **Load from your computer**, opens a saved program
again, with its blocks.

![TurboWarp's File menu open: Load from your computer opens a saved program, Save to Robot arm.sb3 is marked not this one, and Save as... is ringed](images/turbowarp-file-menu.png){ .framed }

## Block Reference

One **square** is 5 cm: one square of the floor grid. **x** is forward,
**y** is left, and **z** is up, all measured from the arm's base.

| Group | Blocks | What they do |
|---|---|---|
| **Arm** (blue) | move [forward, back, left, right, up, down] (N) squares; move to x y z; move above the [thing]; move down until the arm stops; point the gripper [down, level, free]; go home; set arm speed to [slow, normal, fast, fastest] | move the arm |
| | tool [x, y, z]; arm ready?; arm message; [show, hide] the arm picture | where the arm is, and whether it can move |
| **Tool** (orange) | use the [gripper, magnet, nothing]; [open, close] the gripper; turn the magnet [on, off]; magnet on?; tool on the arm; holding something?; what the gripper holds | the gripper or magnet on the arm on the screen |
| **Things** (green) | add a [colour] [thing] at x y height; move the [thing] to x y; make the [thing] colour; remove the [thing]; the last thing added; [thing] [x, y, z] | add and move things in the simulation |
| **World** (purple) | set the background to [plain, space, the Moon, Mars, Earth, a spaceship bay]; set the [sky, ground] colour; set the light to [day, sunset, night, dark]; set the light colour; turn the flashlight [on, off]; [show, hide] the walls; turn the invisible walls [on, off]; [show, hide] the floor grid; start the scene over | change the simulation's world |
| **Mission** (pink) | when the mission's tower is built; tower built?; blocks in the tower; put the blocks back; say [phrase] out loud; say my own words out loud | the mission's goal, and the station's voice |

**use the [tool]** changes the tool of the arm on the screen only, and
restarts the simulation with it, so anything a program added is gone. Put
it first in a program. The real arm's tool is never changed by a program.

**The World blocks change only the simulation.** They never touch the
room's real lights or the real arm.

### Mission-Only Blocks

The tower blocks, **move above the [thing]** and the lists of things need
a mission with a simulation scene open, such as **Block Tower Training**,
and the cameras window on **SIMULATION**. Without one, the block says what
to do first. The World and Things blocks also work with no mission open.

### Speech Blocks

**say [phrase] out loud** picks from the station's own list of phrases,
and the station's voice reads it. **say my own words** only shows while a
grown-up has ticked **Let block code say typed words** in the mission
list's **Options** (it asks for the PIN). That lasts until the station
closes. Rude words are refused, but no filter catches everything: turn it
on only while you are watching.

## Block Code Messages { #messages }

The MISSION LOG's block code messages, and what to do about each, are in
[MISSION LOG Messages](../fix/messages.md#block-code).

If the station says **TurboWarp is not installed on this computer**, block
code is on but there is nothing to make programs in: ask whoever looks
after the station computer to install it.
