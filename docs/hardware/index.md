# Hardware Docs

What the exhibit is made of, what each part does, and how it is powered.
Everything on this page comes from the project's engineering notes, which
are dated: where a part is still being built, it says so.

!!! check "To check"
    - [ ] Where each part is, with a photo of each
    - [ ] Which wall sockets and power strips feed what, and whether the
          camera hub's power brick is on one of the smart plugs
    - [ ] How many of the six cameras are fitted now
    - [ ] After a power cut, whether opening the station switches the
          lights' plug back on, or it has to be switched on by hand

## Components

| Part | What it does |
|---|---|
| **Station computer** (Dell OptiPlex 5060) | Runs the station: its two windows, the 3D view of the arm, and the software that moves the arm. The game controller plugs into it. |
| **The robot arm** (myCobot 280 JN, by Elephant Robotics) | The arm itself. It has its own small computer inside, which takes about two minutes to start after its power comes on. |
| **Camera computer** (Raspberry Pi 4B) | Runs the cameras, and sends their pictures to the station computer. |
| **Cameras** | On a USB hub with its own power brick. The station is set up for six: one on the arm's wrist, one overhead, and one in each of the four corners. |
| **Router** (TP-Link Archer) | The exhibit's own network. The computers are cabled to it, and the smart plugs join its Wi-Fi. It has no internet. |
| **Room lights** | LED strips, driven by a small controller board (an ESP32) through a lighting decoder. |
| **Smart plugs** (three) | Let the station switch the arm, the camera computer and the room lights on and off. |
| **Game controller** (Logitech F310) | One way for students to control the arm: see [Arm Controls](../operate/control-the-arm.md#the-game-controller). |
| **Control panel** | A panel of sticks, buttons and switches, with its own small computer. **Still being built.** |

### Arm Cords and End Plate

- [Arm Cords](arm-cords.md): what plugs into the arm, and where.
- [Arm End Plate](arm-end.md): the plate that carries the camera,
  the flashlight and the tools, how it goes together, and its parts to
  print.
- [Arm Replacement](../fix/replace-the-arm.md): when the arm wears out.

### Arm Tools

The **TOOL** menu in the ARM VIEW lists what can be fitted: **Flexible
gripper**, **Adaptive gripper**, **Lidar** (a spinning laser that measures
distances in one flat slice; the station builds a 3D picture of the room
from its slices as the arm moves it), **Magnet**, and **Nothing**. Change it only after fitting
that tool; see [Arm Tools](../operate/change-the-tool.md).

### Flashlight and Door Switch

The **flashlight** is a small light on the arm, beside its camera. The
**Flashlight** slider in CONTROLS dims it (see
[Arm Controls](../operate/control-the-arm.md#manual-mode)). It is
wired to a small controller board (an ESP32), which is plugged into the
arm's own computer, so the station can reach it only while the arm is on.
The magnet is switched by the same board.

The **door switch** is a magnetic switch on the enclosure's door, wired to
the same board. When the door opens or shuts, the MISSION LOG says **THE
DOOR IS OPEN** or **THE DOOR IS SHUT**.

!!! warning "An open door holds the real arm"
    While the door is open, or the station cannot tell that it is shut,
    the real arm stays still: see
    [Arm Stopped](../fix/arm-stopped.md#the-arm-waits-for-the-door). Still
    press **STOP** first if someone has to reach in. If the switch breaks,
    **Don't stop the arm when the door is open**, in Options, lets the arm
    move with the door open.

!!! check "To check"
    - [ ] Photos of the flashlight, the board, and the door switch
    - [ ] Whether the door's messages appear on the station computer

## Power and Smart Plugs

The station switches three smart plugs by itself. You can also switch
them from the **Power Switches** icon while the station is closed (see
[Arm Power Problems](../fix/arm-wont-switch-on.md#power-switches)).

| Smart plug | Powers | After a power cut |
|---|---|---|
| Plug 1 | the camera computer | comes back **on** by itself |
| Plug 2 | the robot arm (one cord for its computer and its motors) | stays **off** |
| Plug 3 | the room lights (the lighting decoder and its controller board) | stays **off** |

After a power cut, opening the station switches the arm back on, as at the
start of every day. So does **RESTART EVERYTHING**, when the station shows
**THE POWER WAS CUT**: see
[Station Restart](../fix/restart-the-station.md#emergency-stop).

!!! danger "Never pull the camera computer's power while it is running"
    Use **RESTART CAMERAS**, or SHUT DOWN, which switch it off safely
    first.

### Manual Power-On Order

If everything is off at the wall, switch on in this order. The router
comes first, because every computer gets its network address from it.

1. The router
2. The station computer
3. The rest, in any order: the station switches the arm and the camera
   computer on through their plugs when it opens, and the camera hub may
   be switched on before or after the camera computer.

## Network

The station computer, the camera computer and the arm are cabled to the
exhibit's own router, and the smart plugs join its Wi-Fi. The router
has no internet, and the station does not need any.

Addresses, passwords and Wi-Fi names are deliberately **not** on this
public website. They are in the project's engineering notes.

!!! check "To do"
    - [ ] Decide where teachers can find the network details if they need
          them (not on this website)

## Planned Pages

- **Mechanical:** assembly instructions, the parts list (BOM) with
  suppliers, and the enclosure
- **Electrical:** wiring diagrams and pinouts
- **The control panel**, once it is finished
- **Spare parts:** what to keep on hand, and where to buy it
