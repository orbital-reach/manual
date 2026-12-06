# Flashlight Board Wiring

The **flashlight board** is a small ESP32 board on the arm. It dims the
flashlight, reads the enclosure's door switch and the motion sensor on the
arm's head, and switches the magnet. It plugs into the arm's USB strip,
which gives it its power and carries the station's messages to it through
the arm's own computer. So it is on only while the arm's plug
(**REAL ARM**) is on. See [Arm Cords](arm-cords.md).

!!! check "To check: draft written by Claude from the engineering notes"
    - [ ] Where the board is fixed, and a photo of it with every wire
          labelled
    - [ ] Whether the old vibration sensor's cord, still in the arm's
          cable bundle, is still wired to the board's **D34**, **VIN** and
          **GND**
    - [ ] Where the buck converter, the L298N and the magnet's power
          supply are
    - [ ] What the buck converter is set to, measured at the L298N's
          **+12V** terminal and at the magnet's own two wires
    - [ ] Whether the L298N's **+5V** terminal is wired to anything
    - [ ] Whether the door switch's wire has the 10 kΩ resistor and the
          100 nF capacitor that were suggested for a long wire, and how
          long the wire is

!!! danger "Switch the arm's plug off first"
    Rest the arm and close the station as at the end of the day (see
    [Daily Shutdown](../operate/end-the-day.md)): that lowers the arm and
    switches smart plug 2, **REAL ARM**, off. The board, the arm's USB
    strip and the magnet's power supply all go off with it. Never plug or
    unplug anything on the arm while its plug is on.

![The flashlight board, an ESP32, in the middle. The flashlight on D27, VIN and GND, through a transistor. The door switch on D33 and GND. On D34, VIN and GND, maybe still, the cord of a vibration sensor that is no longer fitted. The motion sensor on 3V3, GND, D21 and D22. The magnet driver, an L298N, on D25, D26 and GND, with a buck converter feeding it and the electromagnet on its outputs; the buck converter's own power supply is on smart plug 2, REAL ARM. The board's USB cable goes to the arm's USB strip.](images/flashlight-board-wiring.svg)

Pins go by the name printed beside each pin on the board, such as **D27**,
**D33** or **3V3**. **VIN** is the board's 5 V pin: nothing on it is
printed "5V". The board has several **GND** pins; any of them will do.

## Flashlight

| # | From | To |
|---|---|---|
| 1 | board **VIN** | the flashlight's **+**, its centre contact |
| 2 | the flashlight's **-**, its spring and case | the 2N3904's **C** |
| 3 | the 2N3904's **E** | board **GND** |
| 4 | board **D27** | a 4.7 kΩ resistor, then the 2N3904's **B** |
| 5 | a 10 kΩ resistor | from the 2N3904's **B** to its **E** |

![The flashlight switch drawn as a circuit: VIN to the flashlight's plus, the flashlight's minus to the 2N3904's collector, its emitter to GND, D27 through 4.7 kilohms to its base, and 10 kilohms from the base to GND.](images/flashlight-switch.svg){ width="560" }

- The flashlight is an ordinary three-battery flashlight with its
  batteries taken out. **Its own switch is left on**; the board dims it.
- The 10 kΩ resistor keeps the light off while the board starts up.
- **The flashlight's case must never touch anything connected to
  ground.** Its - side is not ground: if its case touches ground, the
  light stays on whatever the slider says.

## Door Switch

| # | From | To |
|---|---|---|
| 1 | the switch, either wire | board **D33** |
| 2 | the switch, the other wire | board **GND** |

A magnetic switch on the enclosure's door, with its magnet beside it while
the door is shut. Its two wires can go either way round.

**A cut wire reads as an open door**, never as a shut one, and while the
door reads open the real arm stays still (see
[THE ARM WAITS FOR THE DOOR](../fix/arm-stopped.md#the-arm-waits-for-the-door)).
The MISSION LOG says **THE DOOR IS OPEN** or **THE DOOR IS SHUT** each
time it changes. If it says the door is open while the door is shut,
check this wire and the magnet's place first.

## Motion Sensor

| # | Motion sensor (BNO055 breakout) | Board |
|---|---|---|
| 1 | **VIN** | **3V3** |
| 2 | **GND** | **GND** |
| 3 | **SDA** | **D21** |
| 4 | **SCL** | **D22** |
| | **ADR** | not connected |

!!! warning "3V3, not VIN"
    The sensor's VIN goes to the board's **3V3** pin. On the board's VIN
    (5 V), the sensor's SDA and SCL could rest at 5 V, more than the ESP32's
    pins take.

The sensor sits on the arm's head, behind the wrist camera.

## Vibration Sensor Cord

**The vibration sensor is no longer fitted**, but its cord is still in
the arm's cable bundle. The sensor, a Phidgets 1104, was wired like this,
and the cord may still be (see the check list above):

| # | From | To |
|---|---|---|
| 1 | the sensor's **+5V** | board **VIN** |
| 2 | the sensor's **GND** | board **GND** |
| 3 | the sensor's signal | a 10 kΩ resistor, then board **D34** |
| 4 | board **D34** | a 15 kΩ resistor, then board **GND** |

## Magnet

| # | From | To |
|---|---|---|
| 1 | the magnet's power supply's **+** | the buck converter's **IN+** |
| 2 | the magnet's power supply's **-** | the buck converter's **IN-** |
| 3 | the buck converter's **OUT+** | the L298N's **+12V** terminal |
| 4 | the buck converter's **OUT-** | the L298N's **GND** |
| 5 | board **GND** | the L298N's **GND** |
| 6 | board **D25** | the L298N's **IN1** |
| 7 | board **D26** | the L298N's **IN2** |
| 8 | a 10 kΩ resistor | from **IN1** to **GND** |
| 9 | a 10 kΩ resistor | from **IN2** to **GND** |
| 10 | the L298N's **OUT1** | the magnet, either wire |
| 11 | the L298N's **OUT2** | the magnet, the other wire |

On the L298N: the **ENA** jumper on, the **ENB** jumper off, and **IN3**,
**IN4**, **OUT3** and **OUT4** left empty.

- **The two 10 kΩ resistors keep the magnet off** while the board starts
  up. Never leave IN1 or IN2 unconnected.
- **The magnet** is a 5 V electromagnet (Adafruit 3872, 0.22 A). The L298N
  loses some voltage, and needs at least 5.8 V on its +12V terminal to
  follow the board's 3.3 V signals (its datasheet). Set the buck converter
  so that the magnet's own two wires read about 5 V while it is on.
- IN1 on is the magnet on. IN2 on, for a moment, reverses it, to let go of
  a part that sticks.

## Engineering Notes

The board's program is in the project's code at `firmware/flashlight/`.
The notes are `docs/flashlight.md` (sections 2, 10, 11 and 12) and
`docs/electromagnet.md` (sections 3 and 10).
