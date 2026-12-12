# Power and Network

How mains power reaches everything in the enclosure and at the control
station, and how the exhibit's computers, smart plugs and controller boards
reach each other.
The pages after this one go down to each wire:
[Control Panel Wiring](control-panel-wiring.md),
[Room Lights Wiring](room-lights-wiring.md) and
[Flashlight Board Wiring](flashlight-board-wiring.md).

!!! danger "Switch the power off before you touch a wire"
    Switch the part's smart plug off first. For anything on the arm, rest
    the arm and close the station as at the end of the day (see
    [Daily Shutdown](../operate/end-the-day.md)): its plug then goes off
    with the arm lowered. The other plugs can be switched off from the
    [Power Switches Icon](../maintain/power-switches.md). For the control
    panel, unplug its power cable and its computer's power. Never plug or
    unplug anything on the arm while its plug is on: see
    [Arm Cords](arm-cords.md).

## Power Distribution

![Power from the wall socket goes through a relay that the emergency stop cuts, into a surge protector in the bottom of the enclosure. The router and three smart plugs plug into the surge protector. Plug 1, CAMERAS: the camera computer's power supply and the power supply of the cameras' USB hub, whose USB cable goes to the camera computer. Plug 2, REAL ARM: the arm's power supply, the power supply of the arm's USB strip, and the magnet's power supply, which feeds the flashlight board's buck converter. Plug 3, ROOM LIGHTS: the 24 V supply for both lighting decoders and the enclosure's two cooling fans, and the lights board's USB power brick. The station computer, its screens and the control panel are not behind the emergency stop.](images/power-distribution.svg)

- **The emergency stop cuts everything in the enclosure**, the router
  included: it opens the relay between the wall socket and the surge
  protector. It does not cut the station computer or the control panel,
  which have surge protectors of their own: see
  [Control Station](#control-station).
- **Each smart plug carries one group of parts**, and switching the plug
  switches the whole group:
    - **Plug 1, CAMERAS:** the camera computer, and the powered USB hub
      the cameras plug into. The hub's USB cable goes to the camera
      computer.
    - **Plug 2, REAL ARM:** the arm, the arm's USB strip, and the magnet's
      power supply, which feeds a buck converter wired to the flashlight
      board (see
      [Flashlight Board Wiring](flashlight-board-wiring.md#magnet)).
    - **Plug 3, ROOM LIGHTS:** the 24 V supply for both lighting decoders
      and the enclosure's two cooling fans, and the lights board's USB
      power brick.
- **The arm's USB strip goes off with the arm.** The flashlight board, the
  wrist and overhead cameras and the lidar are plugged into it, so all of
  them go off when the arm's plug does.
- **The cooling fans go off with the room lights' plug**, because they
  are on it.
- What each plug does after a power cut, and the order to switch things on
  by hand: [Power and Smart Plugs](index.md#power-and-smart-plugs).

## Control Station { #control-station }

![Power at the control station: a wall socket feeds surge protector A, under the control station. Into A: the control panel computer's 5 V supply, into the Pi's micro-USB socket; the panel lights' 12 V supply, on the panel's power cable; and surge protector B. Into B: the station computer, the monitors and the speaker. Neither surge protector is behind the emergency stop. Cables into the station computer: the monitors by DisplayPort; the keyboard and mouse, the game controller, and the Bluetooth and Wi-Fi adapters by USB; network cables to the router and to the control panel's computer; and the speaker by an audio cable.](images/control-station.svg)

- **Two surge protectors under the control station** power it from a
  wall socket. **Neither is behind the emergency stop.**
    - **Surge protector A** plugs into the wall socket. Into it: the
      control panel's two supplies, and surge protector B.
    - **Surge protector B** plugs into A. Into it: the station computer,
      its monitors and the speaker.
- **The control panel has two supplies:** a 5 V one into its computer's
  micro-USB socket, and a 12 V one, on the panel's power cable, for its
  lights only. Its computer feeds the panel's chips and displays from its
  own pins: see [Control Panel Wiring](control-panel-wiring.md#panel-power).
- **Into the station computer:**
    - the **monitors**, each by a DisplayPort cable;
    - the **keyboard, mouse and game controller**, and the USB
      **Bluetooth and Wi-Fi adapters**, into its USB sockets;
    - the **speaker**, by an audio (aux) cable into its audio socket;
    - two **network cables**: one to the router, through a **USB network
      adapter** in a blue USB socket, and one straight to the control
      panel's computer, in the station computer's own network socket.

## Network and USB Cables { #network }

![The router in the middle. Cabled to it: the station computer, the camera computer and the arm's own computer. The control panel's computer is cabled to the station computer, not to the router. The game controller, keyboard and mouse are on the station computer's USB. On the router's Wi-Fi: the three smart plugs and the lights board. Below the camera computer, by USB: the cameras' USB hub, and into the hub the four corner cameras, front-left, front-right, back-left and back-right. Beside the arm, by USB: the arm's USB strip, and into the strip the wrist camera, the overhead camera, the flashlight board, and the lidar while it is the tool.](images/network.svg)

- **Cabled to the router:** the station computer, the camera computer and
  the arm's own computer.
- **The four corner cameras** plug into the **cameras' USB hub**, which
  has its own power supply, on plug 1, and one USB cable to the camera
  computer. Each camera stays in its own socket on the hub: after a cord
  has been moved, the camera computer's
  [Check-Only Run](../maintain/replace-the-camera-computer.md#check-only-run)
  says whether each camera is where it should be.
- **The wrist and overhead cameras, the flashlight board and the lidar**
  plug into the **arm's USB strip**, which has its own power supply, on
  plug 2, and one USB cable to the arm. Which of them needs its own
  socket: [Arm Cords](arm-cords.md).
- **The control panel's computer is cabled straight to the station
  computer**, not to the router: from the Ethernet socket of the
  panel's computer, inside the panel, to the station computer's own
  Ethernet socket.
- **On the router's Wi-Fi:** the three smart plugs and the lights board.
- **The flashlight board is not on the network.** It is plugged into the
  arm's USB strip, and the station reaches it through the arm's computer.
- The router has no internet, and the station does not need any.
  Addresses, passwords and Wi-Fi names are in the project's engineering
  notes, not on this public website.

## Drawing Files

These drawings are pictures that open in any web browser, with or without
the internet. Nothing needs to be installed to read them.
