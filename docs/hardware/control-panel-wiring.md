# Control Panel Wiring

The control panel has its own small computer, a **Raspberry Pi 3 B+**, and
two hand-soldered boards. The **input board** reads every switch, button,
knob, stick and slider; the **output board** lights the lights and runs the
three number displays. This page has the panel's **schematic**, drawn in
KiCad from the builders' drawing and from testing the panel, and tables of
which part is on which pin.

For what each part does, see [Control Panel](../operate/control-panel.md).
This page uses its names, as printed on the panel, and its numbers and
letters.

!!! danger "Unplug the panel first"
    Unplug the panel's 12 V power cable and its computer's power before
    touching a wire.

![The panel's Raspberry Pi in the middle. On its left: the input board, five 74HC165 chips that read 33 inputs from the switches, buttons, knobs and sticks, on GPIO 23, 25 and 24; the ADC that reads the three sliders, on GPIO 21 and 20; and switch 1 on GPIO 3. On its right: the output board, three 74HC595 chips each driving a ULN2803 that lights the 20 lights, on GPIO 17, 27, 22 and 18; and a 74HCT125 that passes GPIO 10, 11 and 8 to three chained MAX7219 chips, one for each display. Power: 3.3 V from the Pi's pin 1, 12 V for the lights through a fuse, and 5 V for the displays from the Pi's 5 V pins, through a terminal marked +5.5V.](images/control-panel-wiring.svg)

## Schematic { #schematic }

The panel's schematic, as built, on five pages. **Click a page to open it
full size**, then zoom in (++ctrl+plus++). The PDF below holds all five.

=== "1. Overview"

    [![Page 1 of the schematic: the Raspberry Pi 3 B+, with the signal on each GPIO pin the panel uses and every other pin marked not connected; switch 1 from GPIO 3 (pin 5) to ground; the power, J1, the screw terminal for the 12 V cable, through the 3 A fuse F1, with +5 V and +3.3 V from the Pi; and the four other pages](images/control-panel-sheet-1-overview.svg)](images/control-panel-sheet-1-overview.svg)

=== "2. Input Board"

    [![Page 2: the five 74HC165 chips, IR1 to IR5, chained, each input with its own 10 kΩ resistor up to 3.3 V; and the ADS1115 ADC, with the three sliders on A0, A1 and A2](images/control-panel-sheet-2-input-board.svg)](images/control-panel-sheet-2-input-board.svg)

=== "3. Controls"

    [![Page 3: every switch, button, knob, stick and slider on the faceplate, by its number and printed name, each contact between ground and its input](images/control-panel-sheet-3-controls.svg)](images/control-panel-sheet-3-controls.svg)

=== "4. Lights"

    [![Page 4: the three 74HC595 chips, OR1 to OR3, chained, each driving a ULN2803A, their enables on GPIO 18 with a 10 kΩ resistor up to 3.3 V; and the 20 lights, each from 12 V to its ULN2803A output](images/control-panel-sheet-4-lights.svg)](images/control-panel-sheet-4-lights.svg)

=== "5. Displays"

    [![Page 5: the 74HCT125 that turns the Pi's signals into 5 V ones, and the three chained MAX7219 chips, each with its two screw terminals and its 4-digit display: M, SPEED; L, PERIOD IN MISSION; K, CURRENT TIME](images/control-panel-sheet-5-displays.svg)](images/control-panel-sheet-5-displays.svg)

### Schematic Files

| File | What it is for | Size |
|---|---|---|
| [`control-panel-schematic.pdf`](control-panel-schematic/control-panel-schematic.pdf) | All five pages: read, zoom into or print (A3) in any PDF reader | 520 KB |
| [`control-panel.kicad_pro`](control-panel-schematic/control-panel.kicad_pro) | The KiCad project: open this one in KiCad | 1 KB |
| [`control-panel.kicad_sch`](control-panel-schematic/control-panel.kicad_sch) | Page 1, Overview | 53 KB |
| [`input-board.kicad_sch`](control-panel-schematic/input-board.kicad_sch) | Page 2, Input Board | 142 KB |
| [`panel-controls.kicad_sch`](control-panel-schematic/panel-controls.kicad_sch) | Page 3, Controls | 83 KB |
| [`output-lights.kicad_sch`](control-panel-schematic/output-lights.kicad_sch) | Page 4, Lights | 105 KB |
| [`output-displays.kicad_sch`](control-panel-schematic/output-displays.kicad_sch) | Page 5, Displays | 135 KB |

**To open it in KiCad**, download the six KiCad files (all but the PDF)
into one folder, then open `control-panel.kicad_pro`. KiCad is free, for
Windows, macOS and Linux, from
[kicad.org](https://www.kicad.org/download/); these files need version 7
or later. Saved from a newer KiCad, they take on that version's format.

**How it was made:** a script in this manual's repository,
`scripts/panel_schematic.py`, drew it from the builders' two drawings and
the panel's tests. It then had KiCad list every connection on the pages, and
checked all 603 pins against its own tables. **To change the schematic,
edit it in KiCad**, then export the PDF again (**File → Plot**), and each
page as an SVG for the pictures on this page. Running the script again
would overwrite edits made in KiCad.

The project's code also holds a **KiCad design** for a printed circuit
board for the panel (the `pcb` folder). **That design is not what is in
the panel**, which is hand-soldered on prototype boards, and its schematic
is not this one.

### Where the Panel Differs From the Builders' Drawing

The panel's builders drew it by hand as they built it (the drawing is in
the project's
[archive](https://github.com/orbital-reach/archive/tree/main/control-station/control-panel#the-builders-drawings)).
The schematic follows the panel as tested since. Where the two differ, **go by the
schematic and the tables below**:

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
4. **The three 74HC595s are chained**, each one's QH' into the next one's
   SER: lit one at a time on 2026-12-04, each of the 24 outputs lit one
   light, or none. The drawing puts every SER on GPIO 17.
5. **Which part is on which input has changed**: the panel was rewired
   after the drawing, and a repair on 2026-12-04 moved switches 2, 4 and
   6. The tables below were measured on the panel.

The builders later drew the panel in KiCad too (revision 4, dated
2026-12-10; its PDF is in the project's
[archive](https://github.com/orbital-reach/archive/tree/main/control-station/control-panel#the-builders-drawings)).
It agrees with points 1, 2 and 4 above. It does not say which control or
light is on which pin of the chips, and names the controls only by number:
the tables below, measured on the panel, say which part is where. The
schematic takes six things from it: the fuse, F1, is 3 A slow-blow,
5 x 20 mm; GPIO 18 goes to every 74HC595's enable (pin 13), with a 10 kΩ resistor
up to 3.3 V, where the hand drawing put the enables on ground; each
MAX7219's current resistor (ISET) is 68 kΩ; the ROTATE knob's CLK is on
IR1.B and its DT on IR1.C; the ADC's ADDR pin is on ground, which the hand
drawing does not show; and the 74HCT125's unused fourth gate has its
enable and its input on ground, where the hand drawing put the enable on
5 V. Its barrel jack, J2, is the connector at the 12 V supply's end of the
panel's 12 V cable; the cable's other end goes into a screw terminal on
the output board, J1 here.

## Raspberry Pi Pins

Each pin is given two ways: as the number the software uses (**GPIO 17**)
and as its place on the Pi's 40-pin header (**pin 11**). On the panel, the
pins come out on a red breakout board printed with each GPIO name.

| Header pin | GPIO | Goes to |
|---|---|---|
| 1 | (3.3 V) | both boards' 3.3 V line |
| 2 and 4 | (5 V) | the output board's "+5.5V" terminal: the 74HCT125 and the MAX7219s |
| 5 | GPIO 3 | switch 1 (OFF / ON); its other side to ground |
| 16 | GPIO 23 | input board: every 74HC165's load |
| 22 | GPIO 25 | input board: every 74HC165's clock |
| 18 | GPIO 24 | input board: the data out of the last chip, IR5 |
| 40 | GPIO 21 | ADC: SDA |
| 38 | GPIO 20 | ADC: SCL |
| 11 | GPIO 17 | output board: the data into the first chip, OR1 |
| 13 | GPIO 27 | output board: every 74HC595's clock |
| 15 | GPIO 22 | output board: every 74HC595's latch |
| 12 | GPIO 18 | output board: every 74HC595's enable (pin 13), with a 10 kΩ resistor up to 3.3 V |
| 19 | GPIO 10 | through the 74HCT125 to MAX1's data in |
| 23 | GPIO 11 | through the 74HCT125 to every MAX7219's clock |
| 24 | GPIO 8 | through the 74HCT125 to every MAX7219's load |
| any GND | (ground) | both boards' ground |

The panel's network cable runs from the Pi's Ethernet socket, inside the
panel, straight to the station computer's own Ethernet socket, not to the
router: see [Power and Network](power-and-network.md#network).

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
| 19 | ROTATE knob | CLK IR1.B, DT IR1.C |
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
chips need. The project bought an SN74AHCT125N (a 74AHCT125) for it,
where the builders' drawings name a 74HCT125: either works here, because
both read 2 V or more as high when powered at 5 V.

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
| 3.3 V | the 74HC165s and their resistors, the ADC, the sliders, the ROTATE knob, the 74HC595s and GPIO 18's resistor | the Pi's 3.3 V pin (pin 1) |
| 5 V | the 74HCT125 and the three MAX7219s, through the output board's terminal marked "+5.5V" | the Pi's 5 V pins (2 and 4) |
| 12 V | the lights only, through a glass fuse on the output board: 3 A slow-blow, 5 x 20 mm | the panel's own 12 V supply, through a barrel-jack connector into the panel's 12 V cable, whose two wires go into a screw terminal on the output board |
| the Pi | everything above but the lights | its own 5 V supply, into its micro-USB socket |

**Both supplies, the Pi's and the 12 V one, plug into surge protector A**
under the control station, which is not behind the emergency stop: see
[Power and Network](power-and-network.md#control-station).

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
fault looked like from the Pi in section 12.
