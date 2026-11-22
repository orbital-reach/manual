# Mission Manual

**Welcome, pilot!** You are about to fly a real robot arm. This manual
shows you where everything is, and what it does. Read the **Pilot rules**
first.

!!! check "For grown-ups: a draft, written by Claude from the station's code"
    Print this page for students once it is checked. Before it is:

    - [ ] Read it with a student, and change any word they trip on
    - [ ] Try every control in the tables on the station, and fix any that
          is described wrong
    - [ ] **The control panel's section is not ready to use.** The
          station's map of the panel's wires is older than the panel,
          so most of its controls do something else for now. Check every
          row once that map is fixed.
    - [ ] Photos: the game controller and the control panel, with their
          parts labelled

## Pilot rules

1. **Hands outside the arm's box.** Never reach in while the arm can move.
2. **Something wrong? Press STOP.** The arm freezes. On the game
   controller it is **B**. On the control panel it is the **big round
   button**. Press it again when it is safe to move.
3. **Let go, and the arm stops.** The sticks spring back to the middle
   when you let go.
4. **Go slowly near things.** Choose **Slow** speed.
5. **One pilot at a time.** Everyone else is mission control: read the
   steps out loud, and watch the cameras.
6. **A button that asks for a PIN is for grown-ups.**

## Your two screens

### The main window

![The main window](../operate/images/ops-window.png){ .framed }

| | Name | What it is for |
|---|---|---|
| 1 | **ARM VIEW** | A 3D picture of the arm. It moves when the arm moves. |
| 2 | **Missions** | Choose a mission, and read what to do. |
| 3 | **SHUT DOWN** | For grown-ups only. |
| 4 | **CONTROLS** | Move the arm from here. If you see only one line, press **▲** at its right end to open it. |
| 5 | **MISSION LOG** | What the arm is doing. |

The **MISSION LOG**'s big line is:

- **green** when all is well
- **yellow** when you need to be careful
- **red** when something is wrong

Click (or tap) any message to find out what it means.

### The cameras window

The other screen shows pictures from the cameras. **CAMERAS** shows the
real arm, and **SIMULATION** shows the arm on the screen, in its own
world.

When a camera sees an object with a tag on it, the picture says **TAP TO
SCAN**. Tap the object to open its card and find out what it is.

## Fly a mission

1. Press **CHOOSE A MISSION**.
2. Tap a mission. The stars show how hard it is: one star is the easiest.
3. Read the briefing, then press **START MISSION**.
4. Do each step, then press **NEXT**. **BACK** goes back a step.
   **LISTEN** reads the page out loud.
5. When you see **MISSION ACCOMPLISHED**, you did it! Press **CHOOSE
   ANOTHER MISSION** for the next team.

!!! tip "Letters in brackets"
    Some steps say a letter, like "(W)". The keyboard does not move the
    arm. Use the controls below instead.

## The controls on the screen

![The controls](../operate/images/controls-manual.png){ .framed }

The list at the top right (**1**) says **Manual mode**. Keep it there
unless your teacher says.

| To... | Use... |
|---|---|
| slide the gripper left, right, up or down | the **Local move** stick |
| push the gripper towards what it points at, or pull it back | the **Forward and back** slider |
| turn the whole arm round, or bend it | the **Global move** stick |
| swing the wrist from side to side | the **Swing** slider |
| point the gripper another way | the **Tilt and turn** stick |
| spin the gripper round | the **Spin** slider |
| open or close the gripper | hold **Open** or **Close** (**4**) |
| freeze the arm | **STOP** (**5**) |
| go slower or faster | **Speed** (**7**): Slow, Normal, Fast, Fastest |
| point the gripper at the floor, for picking things up | **Head mode** (**8**): **Downward** |
| keep the gripper level | **Head mode**: **Horizontal** |
| let the gripper point anywhere | **Head mode**: **Free** |
| send the arm home | **ARM POSES**, at the top of the ARM VIEW, then **GO HOME** |
| light the flashlight on the arm | the **Flashlight** slider (**9**) |
| make the station louder or quieter | the **Volume** slider (**10**) |

Leave **Invisible walls** (**6**) lit. It keeps the arm from bumping
into its box.

## The game controller

First press the **Logitech button** in its middle, to switch it on. The
MISSION LOG says **GAME CONTROLLER ON**.

!!! photo "Photo needed: the game controller, with its buttons labelled"

| To... | Use... |
|---|---|
| turn the whole arm round, or bend it (Global move) | the left stick |
| swing the wrist | the right stick, left and right |
| slide the gripper (Local move) | hold **LT**, and use the left stick |
| push the gripper forward or back | hold **LT**, and push the right stick up or down |
| point the gripper another way (Tilt and turn) | hold **RT**, and use the left stick |
| spin the gripper | the cross pad, left and right |
| go faster or slower | the cross pad, up and down |
| open or close the gripper | hold **LB** or **RB** |
| Head mode: Horizontal, Downward, Free | **Y**, **A**, **X** |
| freeze the arm | **B** |
| send the arm home | **BACK** |

## The control panel

!!! photo "Photo needed: the control panel, with each part labelled"

**The three sticks**, along the bottom:

| Stick | Does |
|---|---|
| Left | **Tilt and turn**: point the gripper another way |
| Middle | **Global move**: turn the whole arm round, or bend it |
| Right | **Local move**: slide the gripper left, right, up or down |

**The buttons:**

| Button | Does |
|---|---|
| **Forward** and **Backward** | push the gripper towards what it points at, or pull it back |
| **Open gripper** and **Close gripper** | hold to open or close the gripper |
| **Swing left** and **Swing right** | swing the wrist |
| the turning knob | spin the gripper round |
| **Go home** | send the arm home |
| **Switch joint** | in One joint mode: pick the next joint |
| the big round button | **Help** and **freeze**: the arm stops. Press it again to let it move. |

Most buttons light up while you hold them and they are doing something.

**The two turning switches:**

| Switch | Left | Middle | Right |
|---|---|---|---|
| Head | Downward | Free | Horizontal |
| Mode | One joint | Manual mode | Assisted mode (the station does nothing with it yet) |

**The sliders:** **Arm speed** sets Slow, Normal or Fast. **Volume** and
**Flashlight** do not work yet.

**The switches** and **Go to rest** are for grown-ups.

### SCREEN MODE

When a grown-up turns on **SCREEN MODE** (switch 6), the arm freezes, and
the panel works the screen instead of the arm. A ring shows which button
you are on.

| Control | Does |
|---|---|
| right stick | moves the pointer |
| left stick | jumps to the next button that way |
| middle stick | scrolls |
| **Open gripper** | presses the button the ring is on |
| **Close gripper** | goes back, or closes a box |
| the big round button | freezes the arm, as always |

## If something goes wrong

| What happens | What to do |
|---|---|
| The arm does something you did not want | Let go of everything. Press **STOP** if it keeps moving. |
| The arm will not move | Is **STOP** lit? Press it again to let the arm move. |
| The MISSION LOG says **ARM AT THE INVISIBLE WALL** | The arm is as far as it can go that way. Steer it back the way it came. |
| A message is red | Tap it to read what it means, then ask a grown-up. |
| You are lost | Send the arm home: **ARM POSES**, then **GO HOME**. |
| Anything else | Ask a grown-up. |
