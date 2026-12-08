# Room Lights Wiring

The LED strips that light the enclosure are dimmed by two **lighting
decoders**. The decoders take their orders from the **lights board**, a
small ESP32 board on the exhibit's Wi-Fi, over a DMX cable. DMX is the
stage-lighting signal; here it runs on ordinary network patch cables. How
the station chooses the lighting is on [Room Lighting](../operate/room-lighting.md).

There are six strips. **Strip 3 is on the enclosure's floor**; the other
five, Strips 1, 2, 4, 5 and 6, are on its ceiling.

!!! check "To check: draft written by Claude from the engineering notes"
    - [ ] The order of each output's four terminals as printed on our
          decoders. The close-up follows the decoder maker's drawing,
          whose print is too small to read the order from
    - [ ] Photos: the lights board and the MAX485 with their wires, the
          RJ45 breakout, and each decoder's switches and terminals

!!! danger "Switch the lights' plug off first"
    Switch smart plug 3, **ROOM LIGHTS**, off before touching a wire: see
    [Power Switches Icon](../maintain/power-switches.md). It powers the
    decoders, the strips and the lights board.

![The lights board's TX2, VIN and GND pins go to a MAX485 module's DI, VCC and GND. The MAX485's A, B and GND go to terminals 1, 2 and 7 of an RJ45 breakout. A network patch cable goes from the breakout to decoder 1's DMX IN, and another from decoder 1's DMX OUT to decoder 2's DMX IN. Decoder 1, at DMX address 001, drives strips 1 to 4. Strip 3 is on the enclosure's floor, the other five strips on its ceiling. Decoder 2, at address 013, drives strips 5 and 6; its outputs 3 and 4 are free. Below, one decoder's screw terminals close up: the 24 V supply's + and minus to POWER INPUT, and on each of the four outputs, terminals V+, R, G and B, which take a strip's +, R, G and B wires.](images/room-lights-wiring.svg)

## Lights Board to First Decoder

| # | From | To | |
|---|---|---|---|
| 1 | lights board **TX2** | MAX485 **DI** | the signal |
| 2 | lights board **VIN** | MAX485 **VCC** | 5 V |
| 3 | lights board **GND** | MAX485 **GND** | |
| 4 | MAX485 **DE** and **RE** | MAX485 **VCC** | joined, so the module only sends |
| 5 | MAX485 **A** | RJ45 breakout, terminal **1** | DATA+ |
| 6 | MAX485 **B** | RJ45 breakout, terminal **2** | DATA- |
| 7 | MAX485 **GND** | RJ45 breakout, terminal **7** | ground |
| 8 | the RJ45 breakout's jack | decoder 1's **DMX IN** | a network patch cable |
| 9 | decoder 1's **DMX OUT** | decoder 2's **DMX IN** | a network patch cable |

- **The lights board's pins** go by the name printed beside each pin.
  **TX2** is the pin the board's program calls GPIO 17, and **VIN** is its
  5 V pin: nothing on the board is printed "D17" or "5V".
- The MAX485's **RO** pin is not connected.
- Each decoder has two network jacks: go by the labels printed on the
  decoder, **DMX IN** and **DMX OUT**.
- The lights board is powered by its USB socket, from its own USB power
  brick on smart plug 3 (**ROOM LIGHTS**). It talks to the station over
  the router's Wi-Fi, not a cable.

## Decoder Addresses

Each decoder has a row of ten small switches that set its **address**:
which part of the lights board's signal it obeys. **A switch pushed down
is ON.**

| Decoder | Address | Switches down | Switches up | Its strips |
|---|---|---|---|---|
| 1 | 001 | 1 | 2 to 10 | Strips 1, 2, 3 (the floor's) and 4, on outputs 1 to 4 |
| 2 | 013 | 1, 3 and 4 | 2, and 5 to 10 | Strips 5 and 6, on outputs 1 and 2. Outputs 3 and 4 are free: the lights board already has Strips 7 and 8 for them |

!!! warning "Switch 10 must be UP"
    Switch 10 is not part of the address. Pushed down, it makes the
    decoder ignore the lights board and play its own built-in effects
    (see [Strip Test](#strip-test)).

## Decoder Power and Strips

- **One 24 V supply**, on smart plug 3, powers both decoders. Each
  decoder's **POWER INPUT** has a **+** and a **−** terminal for it.
- **The strips take their power from the decoder.** Each of a decoder's
  four outputs has four terminals: **V+**, shared by the strip's three
  colours, and one for each colour, **R**, **G** and **B**, with the
  output's number. A strip's four wires go to one output: its **+** wire
  to V+, and its R, G and B wires to the terminals with the same letters.
- The decoders are 12-channel DMX decoders, sold as the AZIMOM "12 Channel
  DMX Decoder". Their maker rates them for 5 to 24 V in, and up to 5 A on
  each of the 12 channels: three channels, R, G and B, to each output.

## Decoder Indicator Lights

- **Red** is power.
- **Green flashes** while the decoder is receiving the lights board's
  signal.
- **When the signal stops, the decoder keeps showing the last colours.**
  So a lights board that has stopped working leaves the room lit as it
  was, not dark. To turn the lights off, switch smart plug 3 off.

## Strip Test { #strip-test }

This lights the strips from the decoder alone, with the lights board out
of it. If a strip lights now but not from the station, the strip and the
decoder are fine, and the fault is in the signal: the lights board, the
MAX485 or a patch cable.

1. Photograph the decoder's switches, so they go back the same way.
2. Push switch **10 down**.
3. Set switches 1 to 4 for a colour, and leave 5 to 9 as they are:

    | Every strip on this decoder | Switches 1 to 4 down |
    |---|---|
    | solid red | 1, 3 and 4 (2 up) |
    | solid green | 2, 3 and 4 (1 up) |
    | solid blue | 1, 2, 3 and 4 |

4. **Put the switches back** as in [Decoder Addresses](#decoder-addresses),
   with switch 10 **up**. Until then the decoder ignores the station.

The lights board also has a **Test red-green-blue** effect on its own web
page, which shows one strip red, then green, then blue. If the colours
come in another order, the strip's wires are in the wrong terminals. Its
address and password are not on this public website: they are on the
exhibit's password sheet ([Lost Passwords](../fix/lost-passwords.md) if it
is lost).

## Engineering Notes

The lights board's program and the whole signal chain are in the
project's code, in `firmware/led_strips/`. The decoder's own
manual, its switch tables and what was measured on the bench are in
`docs/led-strips/README.md`.
