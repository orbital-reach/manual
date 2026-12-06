# Control Panel Wiring

The control panel has its own small computer, a **Raspberry Pi 3 B+**, and
two hand-soldered boards. The **input board** reads every switch, button,
knob, stick and slider; the **output board** lights the lights and runs the
three number displays. One of the panel's builders drew the panel as
built. This page is a guide to that drawing, the places where the panel
now differs from it, and which part is on which pin.

For what each part does, see [Control Panel](../operate/control-panel.md).
This page uses its names, as printed on the panel, and its numbers and
letters.

!!! check "To check: draft written by Claude from the engineering notes"
    - [ ] That the drawing's author is happy for it to be on this public
          website
    - [ ] Where the Pi's micro-USB power, the panel's 12 V power cable and
          its "+5.5V" terminal are fed from
    - [ ] **The lights' enable line.** The drawing ties the 74HC595s'
          enable (pin 13) to ground. The panel's program also drives
          GPIO 18 as that enable, and a photo in the full drawing shows a
          GPIO 18 wire to the output board. Which one is built
    - [ ] Light **G** on OR2.QE, and the light in **HELP** (14) on
          OR2.QC: worked out from the check's answers ("3" and
          "help/freeze"), not yet confirmed
    - [ ] Photos of both boards in the panel, with the cables labelled

!!! danger "Unplug the panel first"
    Unplug the panel's 12 V power cable and its computer's power before
    touching a wire.

![The panel's Raspberry Pi in the middle. On its left: the input board, five 74HC165 chips that read 33 inputs from the switches, buttons, knobs and sticks, on GPIO 23, 25 and 24; the ADC that reads the three sliders, on GPIO 21 and 20; and switch 1 on GPIO 3. On its right: the output board, three 74HC595 chips each driving a ULN2803 that lights the 20 lights, on GPIO 17, 27, 22 and 18; and a 74HCT125 that passes GPIO 10, 11 and 8 to three chained MAX7219 chips, one for each display. Power: 3.3 V from the Pi's pin 1, 12 V for the lights through a fuse, and 5 V for the displays from a terminal marked +5.5V.](images/control-panel-wiring.svg)

## Panel Drawing { #drawing }

The builders drew the panel by hand. A schematic of it as built is to come.

The project's code also holds a **KiCad design** for a printed circuit
board for the panel (the `pcb` folder). **That design is not what is in
the panel**, which is hand-soldered on prototype boards. You need KiCad
(free, from [kicad.org](https://www.kicad.org/)) only to open that design.

### Differences From the Drawing

Found by testing the panel since the drawing was made. **Go by these, and
by the tables below, over the drawing.**

1. **Switch 1 (OFF / ON) is on the Pi's pin 5** (GPIO 3) and ground, not
   on pin 3 as drawn. Only pin 5 wakes a Pi that has been shut down.
2. **The ADC's SDA is on GPIO 21** (pin 40) **and its SCL on GPIO 20**
   (pin 38): the drawing labels them the other way round. The Pi is set
   up for it this way, in `/boot/config.txt`:

    ```text
    dtoverlay=i2c-gpio,bus=3,i2c_gpio_sda=21,i2c_gpio_scl=20
    ```

3. **The Pi is a 3 B+.** The drawing was made with an older Pi in the
   panel. Both have the same 40-pin header, so the pin numbers hold.
4. **Which part is on which input has changed**: the panel was rewired
   after the drawing, and a repair on 2026-12-04 moved switches 2, 4 and
   6. The tables below were measured on the panel.

## Raspberry Pi Pins

Each pin is given two ways: as the number the software uses (**GPIO 17**)
and as its place on the Pi's 40-pin header (**pin 11**). On the panel, the
pins come out on a red breakout board printed with each GPIO name.

| Header pin | GPIO | Goes to |
|---|---|---|
| 1 | (3.3 V) | both boards' 3.3 V line |
| 5 | GPIO 3 | switch 1 (OFF / ON); its other side to ground |
| 16 | GPIO 23 | input board: every 74HC165's load |
| 22 | GPIO 25 | input board: every 74HC165's clock |
| 18 | GPIO 24 | input board: the data out of the last chip, IR5 |
| 40 | GPIO 21 | ADC: SDA |
| 38 | GPIO 20 | ADC: SCL |
| 11 | GPIO 17 | output board: the data into the first chip, OR1 |
| 13 | GPIO 27 | output board: every 74HC595's clock |
| 15 | GPIO 22 | output board: every 74HC595's latch |
| 12 | GPIO 18 | output board: the 74HC595s' enable (to check: see above) |
| 19 | GPIO 10 | through the 74HCT125 to MAX1's data in |
| 23 | GPIO 11 | through the 74HCT125 to every MAX7219's clock |
| 24 | GPIO 8 | through the 74HCT125 to every MAX7219's load |
| any GND | (ground) | both boards' ground |

The panel's network cable goes straight to the station computer's own
network socket, not to the router: see
[Power and Network](power-and-network.md#network).

## Control Inputs

Each input is named by its chip and the chip's input letter: **IR3.E** is
input E of chip IR3. Every input is held at 3.3 V by its own 10 kΩ
resistor, and the part connects it to ground: pressed, or switched on,
reads as ground.

| | Part | Input |
|---|---|---|
| 1 | OFF / ON, switch 1 | the Pi itself: GPIO 3 (pin 5) |
| 2 | MONITORS, switch 2 | IR5.G |
| 3 | CAMERA, switch 3 | IR5.E |
| 4 | LIGHTS, switch 4 | IR4.H |
| 5 | CONTROL ARM, switch 5 | IR5.F |
| 6 | INPUT, switch 6 | IR5.H |
| 7 | OPEN GRIPPER | IR1.F |
| 8 | CLOSE GRIPPER | IR1.G |
| 9 | FORWARD | IR1.H |
| 10 | BACK | IR1.E |
| 11 | GO HOME | IR3.G |
| 12 | GO REST | IR3.F |
| 13 | SWITCH JOINT | IR3.H |
| 14 | HELP, the big red button | IR3.E |
| 15 | TURN LEFT | IR4.G |
| 16 | TURN RIGHT | IR4.F |
| 17 | ARM POSITION knob | left IR5.B, right IR5.C; the middle is neither |
| 18 | CONTROL MODE knob | left IR5.A, right IR5.D; the middle is neither |
| 19 | ROTATE knob | IR1.C and IR1.B |
| 20 | BIG MOVE stick | up IR2.C, down IR2.D, left IR2.A, right IR2.B |
| 21 | SMALL MOVE stick | up IR4.D, down IR4.C, left IR4.B, right IR4.A |
| 22 | TILT/TURN stick | up IR3.D, down IR3.C, left IR3.B, right IR3.A |
| 23 | AUDIO slider | ADC A2 |
| 24 | SPEED slider | ADC A0 |
| 25 | LIGHTS slider (the flashlight) | ADC A1 |

**Free inputs:** IR1.A, IR1.D, and IR2.E to IR2.H. **Leave IR4.E unused**:
a part on it misread whenever the panel was handled, and disturbed the
inputs after it.

## Light Outputs

Each output is named by its chip and the chip's output: **OR2.QA** is
output QA of chip OR2. Each light's + goes to the 12 V line and its - to
its chip's ULN2803, which connects it to ground to light it.

| Light | Output |
|---|---|
| A, COMPUTER | OR2.QA |
| B, CAMERA | OR2.QF |
| C, ARM | OR1.QG |
| D, ENCLOSURE | OR2.QG |
| E, HELP | OR3.QB |
| F, beside switch 2 | OR1.QA |
| G, beside switch 3 | OR2.QE |
| H, beside switch 4 | OR3.QE |
| I, beside switch 5 | OR3.QD |
| J, beside switch 6 | OR3.QC |
| in button 7, OPEN GRIPPER | OR1.QB |
| in button 8, CLOSE GRIPPER | OR1.QC |
| in button 9, FORWARD | OR1.QD |
| in button 10, BACK | OR1.QE |
| in button 11, GO HOME | OR1.QF |
| in button 12, GO REST | OR1.QH |
| in button 13, SWITCH JOINT | OR2.QD |
| in button 14, HELP | OR2.QC |
| in knob 17, ARM POSITION | OR2.QH |
| in knob 18, CONTROL MODE | OR2.QB |

**Free outputs:** OR3.QA, and OR3.QF to OR3.QH.

## Displays

The three MAX7219 chips are chained: the Pi's data goes to MAX1 first,
through the 74HCT125, which turns the Pi's 3.3 V signals into the 5 V the
chips need.

| Chip | Display |
|---|---|
| MAX1 | M, SPEED |
| MAX2 | L, PERIOD IN MISSION |
| MAX3 | K, CURRENT TIME |

**Known faults, seen on 2026-12-04 and left for now:** the PERIOD IN
MISSION display's dots do not light, so 5:12 reads `512`; and on the
SPEED display, one segment did not light in a 4 and one in a 7.

## Panel Power

| Supply | Feeds | From |
|---|---|---|
| 3.3 V | the 74HC165s, the ADC and the 74HC595s, on both boards | the Pi's pin 1 |
| 12 V | the lights | the panel's power cable, through a glass fuse on the output board |
| 5 V | the 74HCT125 and the three MAX7219s | the output board's terminal marked "+5.5V" (fed from where: to check) |
| the Pi | | its own micro-USB socket (fed from where: to check) |

The panel is not behind the emergency stop: see
[Power and Network](power-and-network.md).

## Rewiring Checks

**Inputs and outputs move when the panel is rewired**: it has happened
three times. Before using the panel again, check every part, light and
display against these tables, and correct them, with the project's three
check programs: `scripts/panel_input_check.py`,
`scripts/panel_output_check.sh` and `scripts/panel_display_check.sh`. The
station reads its map of the panel from
`src/arm_station/arm_station/resources/gamepads/panel.yaml`, which must be
changed to match.

## Engineering Notes

The panel's notes are in the project's `docs/control-panel.md`: how to
run each check program is in sections 14, 22 and 24, and what each wiring
fault looked like from the Pi in section 12. The builders' full drawing is
`docs/control-panel/capstone-control-board-2026-11-21.pdf`.
