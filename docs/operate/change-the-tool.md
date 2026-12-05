# Change the tool on the end of the arm

The arm can carry one tool at a time on its end. You fit the tool by hand,
then tell the station which one it is, with **TOOL** in the ARM VIEW.

**You need:** the station PIN, and the tool you are fitting.

!!! check "To check: draft written by Claude from the station's code"
    Nobody has yet followed these steps on the station. Before teachers
    use this page:

    - [ ] Change to each tool once, following the steps, and photograph
          how it fits and where its cable plugs in
    - [ ] Choosing **TOOL** while the real arm is off: check that **TURN
          ARM ON** then starts the arm with the new tool
    - [ ] The magnet's push (Magnet on pressed twice): it has not yet
          been tried on the real magnet
    - [ ] Set a home and a rest pose for one tool, and check GO HOME and
          GO TO REST POSE go there

## The tools you can fit

| TOOL | What it is | The two buttons under the sticks say |
|---|---|---|
| **Flexible gripper** | soft fingers that close round a thing | **Open**, **Close** |
| **Adaptive gripper** | fingers that shape themselves to what they hold | **Open**, **Close** |
| **Lidar** | a spinning laser that measures the room: see [Scan the room with the lidar](scan-with-the-lidar.md) | **Pause scan**, **Record scan** |
| **Magnet** | an electromagnet that picks up steel | **Magnet off**, **Magnet on** |
| **Nothing** | the arm's bare end | **Open**, **Close**, which do nothing |

## Change the tool, step by step

1. **Put the arm to rest.** Open **ARM POSES** at the top of the ARM VIEW
   and press **GO TO REST POSE**. Wait for the arm to stop.
2. **If the magnet is on the arm, press Magnet off.** Changing TOOL does
   not switch the magnet off by itself (TURN ARM OFF, in the next step,
   does).
3. **Switch the arm off.** Press **TURN ARM OFF** in CONTROLS. It asks for
   the PIN, then asks you to confirm. Wait for the MISSION LOG to say
   **REAL ARM OFF**.
4. **Take the old tool off and fit the new one.** Plug in its cable, and
   push every wire fully into its socket. Fit the adaptive gripper the same
   way round as the flexible gripper.

    !!! photo "Photo needed: each tool on the arm, and where its cable plugs in"

    !!! danger "Only with the arm's power off"
        Never plug or unplug a gripper's cable while the arm is on. The
        gripper's motor shares one line with all of the arm's motors, and a
        loose wire there stops the whole arm: see
        [The arm is floppy](../fix/arm-is-floppy.md).

5. **Tell the station.** In the ARM VIEW, open **TOOL** and choose the
   tool you fitted. It asks for the PIN, then:

    > *Change what is on the arm to: Magnet? The station restarts the arm's
    > controls with it. The arm stays where it is. Only do this with that
    > tool fitted.*

    Press **Yes**. CONTROLS says *Changing what is on the arm...*, and then
    the arm in the ARM VIEW has the new tool.
6. **Switch the arm on.** Press **TURN ARM ON**. It takes about two
   minutes, then the arm moves to its home position **by itself**. Keep
   hands clear.

The station remembers the tool, even after a restart.

### If TOOL does not match the arm

TOOL only tells the station what is fitted: it cannot see the tool. If
the two differ, the arm in the ARM VIEW is wrong, and so are where the
arm goes home and to rest (each tool has its own,
[below](#home-and-rest-for-each-tool)). Choose the right one in TOOL. With
the real arm on, the station restarts the arm's controls and the arm stays
where it is.

If CONTROLS says *Could not start the arm with that tool*, check TOOL
names the tool that is on the arm, then
[restart the station](../fix/restart-the-station.md).

### The tool during block code

A block program can give the **arm on the screen** a different tool
(see [Block coding](block-coding.md)). TOOL still shows what is on the
real arm, and resting the mouse on it says what the screen arm has. The
screen arm gets the real arm's tool back when **BLOCK CODE** is switched
off.

## Using the magnet { #the-magnet }

- **Magnet on** switches it on, and stays lit while it is on.
  **Magnet off** switches it off, and drops what it holds.
- **Magnet on pressed twice quickly** flips the magnet round for two
  seconds, to push away something that has a magnet in it. Plain steel
  stays stuck either way: use Magnet off to drop it.
- The magnet is always off when the station starts.

## Each tool's home and rest positions { #home-and-rest-for-each-tool }

Each tool has its own **home** (where **GO HOME** and **TURN ARM ON**
take the arm) and its own **rest pose** (where **GO TO REST POSE** puts it
before it is switched off). The tools are different sizes, so a pose that
is safe with one may not be with another. The station uses the ones for
the tool chosen in TOOL.

**GO HOME** and **GO TO REST POSE** are in **ARM POSES**, at the top of
the ARM VIEW. GO TO REST POSE goes home first, then straight down into the
rest pose. Pressing GO HOME again stops the arm on its way.

### Set a new home or rest pose

You can set them only on the real arm. On the arm on the screen, the SET
items are greyed, with the reason over them, for example *Real arm only:
SWITCH TO REAL ARM first*.

1. Move the arm to where you want it.
2. Open **ARM POSES** and press **SET HOME** or **SET REST POSE**. It
   asks for the PIN, then asks you to confirm, naming the tool.
3. Press **Yes**. The station says whether it saved the pose:

| It says | What to do |
|---|---|
| *Saved. Home with the magnet is here from now on.* (or *The arm will rest here...*) | nothing |
| *The arm is going home or to rest. Wait for it to stop...* | wait, then try again |
| *A joint is at the end of its travel...* | move the arm back a little, then try again |
| *Not saved: part of the arm is outside its invisible walls...* (home only) | move the arm back inside, then try again |
| *Not saved: on its way ... the arm would pass lower than it rests...* | for a home: pick one more nearly above the rest pose. For a rest pose: pick one the arm can come straight down into from home |
| *The station cannot tell where the arm is right now...* | wait a moment and try again; if it says the same, [restart the station](../fix/restart-the-station.md) |

Choose a rest pose where the arm can safely go limp. TURN ARM OFF and SHUT
DOWN switch the arm off wherever it is, and whether it stays put when its
power goes depends on the pose you chose.
