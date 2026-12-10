# Hardware Docs

What the exhibit is made of, what each part does, and how it is powered.
Everything on this page comes from the project's engineering notes, which
are dated: where a part is still being built, it says so.

!!! check "To check"
    - [ ] Where each part is
    - [ ] How many of the six cameras are fitted now

## Components

| Part | What it does |
|---|---|
| **Station computer** (Dell OptiPlex 5060) | Runs the station: its two windows, the 3D view of the arm, and the software that moves the arm. The game controller plugs into it. Replacing it: [Station Computer Replacement](../maintain/replace-the-station-computer.md). |
| **The robot arm** (myCobot 280 JN, by Elephant Robotics) | The arm itself. It has its own small computer inside, which takes about two minutes to start after its power comes on. |
| **Camera computer** (Raspberry Pi 4B) | Runs the four corner cameras, and sends their pictures to the station computer. Replacing it: [Camera Computer Replacement](../maintain/replace-the-camera-computer.md). |
| **Cameras** | Six: one in each of the four corners, on a USB hub with its own power brick, cabled to the camera computer; and one on the arm's wrist and one overhead, on the arm's USB strip. |
| **Router** (TP-Link Archer) | The exhibit's own network. The computers are cabled to it, and the smart plugs join its Wi-Fi. It has no internet. |
| **Room lights** | LED strips, driven by a small controller board (an ESP32) through two lighting decoders. |
| **Smart plugs** (three) | Let the station switch the arm, the camera computer and the room lights on and off. |
| **Game controller** (Logitech F310) | One way for students to control the arm: see [Arm Controls](../operate/control-the-arm.md#the-game-controller). |
| **Control panel** | A panel of sticks, buttons and switches, with its own small computer. **Still being built.** Replacing its computer: [Control Panel Computer Replacement](../maintain/replace-the-panel-computer.md). |

### Arm Cords and End Plate

- [Arm Cords](arm-cords.md): what plugs into the arm, and where.
- [Arm End Plate](arm-end.md): the plate that carries the camera,
  the flashlight and the tools, how it goes together, and its parts to
  print.
- [Arm Replacement](../maintain/replace-the-arm.md): when the arm wears out.

### Wiring Diagrams

Power and Network is for anyone. The other three are for whoever repairs
the wiring, and use electronics words (pins, chips, voltages) without
explaining them.

- [Power and Network](power-and-network.md): what each smart plug powers,
  what the emergency stop cuts, what is cabled to what, and the control
  station's power and cables.
- [Control Panel Wiring](control-panel-wiring.md): the panel's computer
  and its two boards, its schematic, drawn in KiCad, and which part and
  light is on which pin.
- [Room Lights Wiring](room-lights-wiring.md): the lights board, the two
  lighting decoders and the LED strips, and a test for one strip.
- [Flashlight Board Wiring](flashlight-board-wiring.md): the small board
  on the arm, with the flashlight, the door switch, the motion sensor and
  the magnet.
- [Project Records](../records/index.md#archive): the project's archive,
  with a copy of every drawing here, the control panel's circuit board,
  and the network's addresses.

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
The magnet is switched by the same board. Which wire goes where:
[Flashlight Board Wiring](flashlight-board-wiring.md).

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
    - [ ] Where the flashlight's board and the door switch are fixed

## Power and Smart Plugs

The station switches three smart plugs by itself. You can also switch
them from the **Power Switches** icon while the station is closed (see
[Power Switches Icon](../maintain/power-switches.md)).

| Smart plug | Powers | After a power cut |
|---|---|---|
| Plug 1 | the camera computer, and the cameras' USB hub | comes back **on** by itself |
| Plug 2 | the robot arm (one cord for its computer and its motors), the arm's USB strip, and the magnet's power supply | stays **off** until the station opens |
| Plug 3 | the room lights (the decoders' 24 V supply, and the lights board), and the enclosure's two cooling fans | stays **off** until the station opens |

The emergency stop cuts all three plugs and the router; it does not cut
the station computer or the control panel, which are on two surge
protectors of their own under the control station. Drawn, with everything
on each plug: [Power and Network](power-and-network.md).

After a power cut, opening the station switches the arm and the room
lights back on, as at the start of every day: their plugs need no
switching by hand. So does **RESTART EVERYTHING**, when the station shows
**THE POWER WAS CUT**: see
[Station Restart](../maintain/restart-the-station.md#emergency-stop).

!!! danger "Never pull the camera computer's power while it is running"
    Use **RESTART CAMERAS**, or SHUT DOWN, which switch it off safely
    first.

### Manual Power-On Order

If everything is off at the wall, switch on in this order. The router
comes first, because the station computer, the camera computer and the
arm talk to each other through it.

1. The router
2. The station computer
3. The rest, in any order: the station switches the arm and the camera
   computer on through their plugs when it opens, and the camera hub may
   be switched on before or after the camera computer.

## Network

The station computer, the camera computer and the arm are cabled to the
exhibit's own router, and the smart plugs and the lights board join its
Wi-Fi. The control panel's computer is cabled straight to the station
computer (see [Power and Network](power-and-network.md#network)). The router
has no internet, and the station does not need any.

Addresses, passwords and Wi-Fi names are deliberately **not** on this
public website. They are in the exhibit's password list, a private page on
GitHub ([Lost Passwords](../fix/lost-passwords.md)).

## Planned Pages

- **Mechanical:** assembly instructions, the parts list (BOM) with
  suppliers, and the enclosure
- **The control panel**, once it is finished
- **Spare parts:** what to keep on hand, and where to buy it
