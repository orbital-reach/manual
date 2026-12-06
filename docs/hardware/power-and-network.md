# Power and Network

How mains power reaches everything in the enclosure, and how the
exhibit's computers, smart plugs and controller boards reach each other.
The pages after this one go down to each wire:
[Control Panel Wiring](control-panel-wiring.md),
[Room Lights Wiring](room-lights-wiring.md) and
[Flashlight Board Wiring](flashlight-board-wiring.md).

!!! check "To check: draft written by Claude from the project's builders' account"
    Power and network as the project's builders described them on
    2026-12-06. On this page:

    - [ ] Where the station computer, its screens and the control panel
          plug in. They are not behind the emergency stop
    - [ ] That the enclosure's two cooling fans run from the lights' 24 V
          supply, as drawn
    - [ ] Photos of the relay, the surge protector and the smart plugs,
          each labelled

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
  protector. It does not cut the station computer or the control panel.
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

## Network

![The router in the middle. Cabled to it: the station computer, the camera computer and the arm's own computer. The control panel's computer is cabled to the station computer, not to the router. On the router's Wi-Fi: the three smart plugs and the lights board. The flashlight board is not on the network: it is plugged into the arm's USB strip.](images/network.svg)

- **Cabled to the router:** the station computer, the camera computer and
  the arm's own computer.
- **The control panel's computer is cabled straight to the station
  computer's own network socket**, not to the router.
- **On the router's Wi-Fi:** the three smart plugs and the lights board.
- **The flashlight board is not on the network.** It is plugged into the
  arm's USB strip, and the station reaches it through the arm's computer.
- The router has no internet, and the station does not need any.
  Addresses, passwords and Wi-Fi names are in the project's engineering
  notes, not on this public website.

## Drawing Files

These drawings are pictures that open in any web browser, with or without
the internet. Nothing needs to be installed to read them. **A dashed box**,
or the words **to check**, mark something the notes do not record: find it
out before relying on it, and correct the page.
