# Arm Cords

What plugs into the arm, and where. Use it when the arm is replaced
([Arm Replacement](../maintain/replace-the-arm.md)), or when a cord has come out.

!!! check "To check: drafted by Claude from the project's notes"
    The notes say what connects to what, but not where each socket is on
    the arm's base, or how the cords run up the arm. Before a teacher
    relies on this page:

    - [ ] The photos below
    - [ ] Which socket on the arm's base the USB strip goes into
    - [ ] Which of the strip's sockets is "port 2" and "port 3" (the
          numbers are the ones the computer counts, which may not match
          any marking on the strip). The set-up program's check says
          whether each camera is in its own socket
    - [ ] Where the flashlight's board is fixed
    - [ ] A photo of the cable organiser, with the slack each cord needs

!!! danger "Only with the arm's plug OFF"
    Plug and unplug the arm's cords only when **Power Switches** shows the
    **REAL ARM** plug OFF. A loose wire on the arm's own motor line once
    stopped the whole arm.

!!! tip "Before you unplug anything"
    Photograph it, and put a numbered piece of tape on each cord with the
    same number beside its socket. Then it goes back the way it was.

## Base Connections

All of this is in the lower chamber, under the floor.

![What plugs into the arm's base: two power adapters from smart plug 2, the network cable to the router, and the USB strip with the flashlight board, the two cameras and the lidar](images/arm-cords.svg)

| Cord | From | To | |
|---|---|---|---|
| the arm's power adapter | smart plug 2 (**REAL ARM**) | the arm's power socket | The arm's own power button is pushed **in** and left in: the plug switches the arm on and off. |
| the USB strip's power adapter | smart plug 2 | the USB strip | So the strip, and everything on it, goes off with the arm. |
| network cable | the arm's network socket | the router, any socket | |
| the USB strip | the arm's USB socket | | **Always the same socket on the arm.** |
| flashlight board | the strip, any socket | | Also reads the door switch and the motion sensor, and drives the magnet. |
| wrist camera | the strip's **port 2** | | **Only its own socket**, or it shows STANDBY. |
| overhead camera | the strip's **port 3** | | **Only its own socket**, or it shows STANDBY. |
| lidar | the strip, any socket | | Only while the lidar is the tool on the arm. |

!!! photo "Photos needed"
    - The arm's base, each side with sockets, with every cord plugged in
    - The USB strip, with each socket's cord, and which is port 2 and 3
    - The arm's power button, pushed in

**Why the cameras are fussy.** The station finds each camera by the socket
it is plugged into: several of the project's cameras report the same serial
number, so their names cannot tell them apart. The flashlight's board and the lidar
each have a name of their own, so they are found in any socket.

## Cords Along the Arm

| Cord | From | To | |
|---|---|---|---|
| wrist camera's USB cable | the camera, on the arm's end | the strip's port 2 | Runs down the arm's side inside the printed cable guard. |
| the flashlight's two wires | the flashlight, on the arm's end | the flashlight board | |
| motion sensor's four wires | the sensor, on the arm's end behind the camera | the flashlight board | |
| gripper's cable | the gripper | the socket on top of the arm | **Grippers only.** Never with the arm on: see [Arm Tools](../operate/change-the-tool.md). |
| lidar's USB cable | the lidar | the strip, any socket | **Lidar only.** |
| magnet's wires | the magnet | its driver board, wired to the flashlight board | **Magnet only.** |
| vibration sensor's cord | nothing: the sensor is no longer fitted | the flashlight board, if still wired (to check) | **Not in use.** It is still in the cable organiser. |

!!! photo "Photos needed"
    - The arm's end from above and from each side, with the camera's cable
      in the cable guard
    - The socket on top of the arm, with a gripper's cable in it
    - The flashlight board, with every wire on it labelled

Which pin each wire goes to on the flashlight board is on
[Flashlight Board Wiring](flashlight-board-wiring.md). The door switch is wired to the same
board, from the enclosure's door.

## Cord Slack { #cord-slack }

The cords of the parts on the arm's end (the wrist camera, the lidar, the
magnet, the motion sensor and the flashlight) run down the arm together,
in the cable organiser, from its end to its base. Each needs enough slack
for the arm to move through its whole reach. **A cord pulled tight as the
arm moves can pull out of its socket**, and the part it serves stops
working. This has happened to the lidar.

- **When a part on the arm's end stops working,** look at its cord first,
  at both ends, with the arm's plug off (above). The wrist camera's
  picture says **STANDBY**; the MISSION LOG says **NO CONTACT WITH THE
  LIDAR** or **NO CONTACT WITH THE FLASHLIGHT**.
- **After changing a tool or re-running a cord,** move the arm slowly
  through its reach in **Single joint mode**, one joint at a time, and
  watch that no cord pulls tight.

## Device Check

With the station closed, the set-up program's check says whether each
camera, the flashlight's board and the lidar are found, and where a camera
is if it is in the wrong socket. It changes nothing. Press **Ctrl+Alt+T**,
paste this with **Ctrl+Shift+V**, and press **Enter**
([Terminal Commands](../maintain/type-a-command.md)):

```bash
~/arm_ws/scripts/new_arm_setup.py --check
```

See [Arm Replacement](../maintain/replace-the-arm.md#run-the-set-up-program)
for what it says.
