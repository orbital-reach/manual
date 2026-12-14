# Control Panel Part Replacement

Most repairs to the control panel are one control (a button, switch,
stick, slider, knob, light or display) swapped from underneath, and take
15 to 30 minutes. The panel's top is held on only by screws, so nothing
has to be cut or prised.

To find which part is at fault first, see
[Control Panel Problems](../fix/control-panel.md). The parts' numbers and
letters are on [Control Panel](../operate/control-panel.md#index); which
wire each is on, on [Control Panel Wiring](../hardware/control-panel-wiring.md).
For the panel's own computer, see
[Control Panel Computer Replacement](replace-the-panel-computer.md).

!!! danger "Power off first"
    Work on the panel only with switch 1 at OFF, the panel dark, and
    surge protector A switched off: [Powering Down](replace-the-panel-computer.md#powering-down).
    Wait a minute for the panel's fan to stop.

## Tools and Spares { #tools }

| Tool | What for |
|---|---|
| Phillips screwdriver | the panel's screws, the sliders' and displays' bolts, the sticks' plates |
| Adjustable wrench or nut driver | the controls' nuts |
| Multimeter | testing switches, lights and power |
| Soldering iron, solder, heat-shrink tubing | joining broken wires |
| Wire strippers and crimper | new connectors |
| Masking tape and a marker | labelling wires before unplugging them |
| A phone's camera | photographing the wiring before changing anything |

Spares worth keeping, from the builders:

| Part | Keep | Why |
|---|---|---|
| Round push button, for a 0.75 in hole | 2 | the most pressed control |
| Square lit button | 1 | |
| Toggle switch with safety cover | 1 | the covers snap off |
| Indicator light, 8 mm | 2 | |
| Stick ball top, M6 thread | 1 | they get unscrewed and lost |
| Slider knob cap | 2 | they pull off easily |
| #8 x 3/4 in wood screws, M3 x 16 mm bolts, nylon standoffs | a few of each | |

Work on a clear table, with a towel down to protect the clear cover and
the printed top.

### Buying Replacement Controls { #buying }

What the project bought for the panel, from its purchase log. **The
panel's lights run on 12 V:** where a listing offers more than one
voltage, choose 12 V. Where a part was bought from more than one listing,
open each and choose the one that looks like the part you are replacing.

| Part | On the panel | Where to buy |
|---|---|---|
| Key switch | switch 1 (OFF / ON) | [Amazon](https://www.amazon.com/dp/B0BFGGK856) |
| Toggle switch, and its safety cover | switches 2 to 6 | Amazon: [switch](https://www.amazon.com/dp/B07WW3WW3F), [cover](https://www.amazon.com/dp/B07L2S38JT) |
| Lit push button, round or square | buttons 7 to 16 | Amazon, four listings: [1](https://www.amazon.com/dp/B0BVP2P8CT), [2](https://www.amazon.com/dp/B07XYXSCGM), [3](https://www.amazon.com/dp/B07WNFG3N7), [4](https://www.amazon.com/dp/B09BKXXRD4) |
| 3-position lit knob | knobs 17 and 18 | [Amazon](https://www.amazon.com/dp/B09MYXKVC3) |
| Rotary knob (a rotary encoder) | ROTATE (19) | [Amazon](https://www.amazon.com/dp/B07WZF1TXX) |
| Arcade stick, with its ball top | sticks 20 to 22 | [Amazon](https://www.amazon.com/EG-STARTS-Arcade-Classic-Competition/dp/B01N2G0H1T) |
| Slider, 60 mm | sliders 23 to 25 | [Amazon](https://www.amazon.com/Heyiarbeit-Potentiometer-Electronic-Variable-Resistors/dp/B09D7P3RWZ) |
| Indicator light | lights A to J | Amazon: [blue](https://www.amazon.com/dp/B0D3SWQQ64), [red](https://www.amazon.com/dp/B0D3T1PF6W) |

Every other part the project bought, the panel's chips and displays
among them, is in its purchase log, with a link for each, in the
project's archive: [Purchase Log](https://github.com/orbital-reach/archive/tree/main/reports-and-logs#purchase-log)
(see also [Project Records](../records/index.md#archive)).

### Files for the Cover, Top and Shelf { #files }

| File | Use it to | Size |
|---|---|---|
| [`Acrylic_Overlay_v4_with_strip_screws_24x16.svg`](panel-parts/Acrylic_Overlay_v4_with_strip_screws_24x16.svg) | laser-cut a new [clear cover](#clear-cover) | 11 KB |
| [`Acrylic_Overlay_v4_with_strip_screws_24x16.dxf`](panel-parts/Acrylic_Overlay_v4_with_strip_screws_24x16.dxf) | the same, for a cutter that takes DXF files | 21 KB |
| [`Orbital_Reach_Poster_v3_tight_holes_11132026_19x15.pdf`](panel-parts/Orbital_Reach_Poster_v3_tight_holes_11132026_19x15.pdf) | print a new [printed top](#printed-top) | 1.1 MB |
| [`Orbital_Reach_Poster_v3_tight_holes_11132026.pptx`](panel-parts/Orbital_Reach_Poster_v3_tight_holes_11132026.pptx) | change the printed top's labels, in PowerPoint or LibreOffice Impress, then save it as a PDF | 1.2 MB |
| [`Pi_Shelf_3D_print.stl`](panel-parts/Pi_Shelf_3D_print.stl) | 3D print a new [computer shelf](#computer-shelf), in PLA | 163 KB |
| [`Pi_Shelf_3D_print.step`](panel-parts/Pi_Shelf_3D_print.step) | change the shelf, in any CAD program | 72 KB |

## Opening the Panel { #opening }

About 15 #8 x 3/4 in screws hold the panel down, two of them through the
clear cover. Its wires have about 6 in of slack, so it tips up without
unplugging anything.

1. **Unscrew the three sticks' ball tops** by hand and put them aside.
   They are too big to pass through the clear cover.
2. **Take out the two screws through the clear cover**, about 5.5 in and
   13.5 in from its left edge and 5 in up from its front edge.
3. **Lift the clear cover straight up** and lay it on the towel.
4. **Take out the rest of the screws** holding the panel down.
5. **Lift the panel's front edge and tip it back** against the back of
   the box, like opening a lid. Do not pull on any wire.
6. **Only if the panel must come right off:** photograph the wiring, label
   each wire with tape, then unplug the connectors.

With the panel tipped up you see two circuit boards on rails, the panel's
computer by the right wall, the fan on the back, and the cable hole in the
left wall. The printed top stays on the panel.

## Replacing a Part { #replacing }

Every control comes out from underneath. Change **one part at a time**, so
wires cannot get mixed up. The printed top names each control beside it.

### Buttons, Switches, Knobs, Lights and Switch 1 { #buttons }

These all mount the same way: the body goes through the panel from above,
and a nut holds it from underneath.

1. **Photograph the back of the part**, to see which wire goes on which
   terminal.
2. **Pull the wires off its terminals.** On the push buttons they are
   push-on connectors: pull the connector, not the wire.
3. **Unscrew the nut** from underneath, and push the part up and out
   through the top.
4. **Fit the new part from the top**, its label or terminals facing the
   same way as the old one's, and tighten the nut. Snug is enough: too
   tight cracks the plastic.
5. **Put the wires back** exactly as in the photo.
6. **For a toggle switch**, snap its safety cover on and check that it
   flips freely. **For a light**, check which way round it goes: its +
   (the longer leg, or the + mark) goes to the + wire.

### Sticks { #sticks }

1. Unscrew the ball top from above.
2. Photograph the wires on the stick's small switches, then pull their
   connectors off.
3. Take out the screws of its mounting plate from underneath, and lower
   the stick out.
4. If only one direction failed, replace just that small switch.
   Otherwise fit a new stick, its shaft up through the 1.25 in hole, and
   screw its plate back on.
5. Put the wires back. The ball top goes back on after the clear cover.

### Sliders { #sliders }

1. Pull off the knob cap.
2. Unsolder or unplug its three wires, noting which goes on which pin. The
   middle pin is the slider's reading.
3. Take out the M3 x 16 mm bolts holding it to its nylon standoffs, and
   fit the new one **the same way round**, so its two ends do not swap.
4. Put the wires back and push the cap on.

### Number Displays { #displays }

1. Unplug the display's wires.
2. Take out the M3 x 16 mm bolts holding it to its nylon standoffs, under
   its 2 x 0.75 in window, and fit the new display in the same place.

### Fan { #fan }

1. Unplug the fan's wires.
2. Take out its four screws from the back of the box.
3. Fit an 80 mm fan the same way round, **blowing out of the box**. An
   arrow on the fan's side shows which way it blows.
4. Plug its wires back in as they were.

### Clear Cover { #clear-cover }

1. Unscrew the three ball tops, take out the cover's two screws, and lift
   the cover off ([Opening the Panel](#opening), steps 1 to 3).
2. Have a new cover laser-cut from the clear cover file
   ([Files](#files)), at 100% scale, in **3 mm clear cast acrylic**.
   Cast acrylic cuts cleanly; extruded acrylic can melt or crack at the
   cut. The file is in inches, with its cut lines in red hairline.
3. Peel the protective film off, lay the cover over the controls, each
   through its cut-out, and drive the two screws until just snug.
4. Screw the ball tops back on.

### Printed Top { #printed-top }

The longest repair: every control comes out of the panel.

1. Take off the clear cover. **Photograph the wiring and label each
   control's wires**, then take every control out
   ([Replacing a Part](#replacing)).
2. Peel off the old printed top.
3. Print the printed top's PDF ([Files](#files)) on matte photo paper, at
   **100% ("actual size", never "fit to page")**, and check that it
   measures exactly 19 x 15 in. A print shop can print it. Matte keeps
   the glare down under the clear cover.
4. Lay it face up on the panel, edges flush, each + mark over the centre
   of its hole.
5. From underneath, cut the paper out of each hole with a craft knife,
   along the hole's edge.
6. Put every control back from its photo, then the clear cover.

### Computer Shelf { #computer-shelf }

The panel's computer sits on a 3D printed shelf, screwed to the inside of
the box's right wall. If the shelf cracks:

1. Photograph the computer, then unplug its cables and lift its wires off
   its header as one, as in
   [Removing the Old Panel Computer](replace-the-panel-computer.md#removing-the-old-panel-computer),
   steps 2 and 3.
2. Unscrew the computer from its four plastic standoffs, and the shelf
   from the wall.
3. 3D print a new shelf from its STL ([Files](#files)), in PLA.
4. Screw the new shelf where the old one was, the computer on it on four
   M2.5 plastic standoffs, and put its wires and cables back from the
   photo.

### Broken Wire on a Circuit Board { #broken-wire }

When controls stop working after the panel was knocked:

1. Follow the wire from the control that stopped down to the circuit
   board, and find the break, usually at a solder joint.
2. Strip about 1/4 in, slide heat-shrink tubing over the wire, solder it
   back, and shrink the tubing over the joint.
3. Tie the wire to a rail or a nearby bundle, so it is not pulled again.

## Closing and Testing { #closing }

1. Check that no wire is pinched along the top of a wall, and that every
   connector is pushed fully on.
2. Lower the panel so it sits flat between the back and the front of the
   box.
3. Screw it down with the #8 x 3/4 in screws, in the same holes.
4. Lay the clear cover on, every control through its cut-out, and drive
   its two screws until just snug: the cover cracks if they are too tight.
5. Screw the three ball tops back on.
6. Switch surge protector A on, and turn switch 1 to ON.

Then, before students use it, check on the station:

- the part you replaced works;
- every other button, switch, knob and light still works;
- all three sticks work in all four directions;
- all three sliders change smoothly from end to end;
- the ROTATE knob turns both ways;
- the fan blows air out of the back;
- the panel does not rock, and the clear cover is not cracked.

If a part now does something else, or nothing, its wires went back on
different inputs: see [Rewiring Checks](../hardware/control-panel-wiring.md#rewiring-checks).

Note the date and the part you replaced, for whoever looks after the panel
next.

The builders' guides to building and repairing the panel, with pictures,
are in the project's archive:
[Control Panel](https://github.com/orbital-reach/archive/tree/main/control-station/control-panel#guides).
Every file for building a new panel box (its walls, top, rails, clear
cover, printed top and shelf, and a 3D model of it) is there too:
[Control Panel Build Files](https://github.com/orbital-reach/archive/tree/main/control-station/control-panel/box/build-files).
So are drawings of the box, with every hole's place and size (useful
when a new control needs a different hole), and a SolidWorks model of it:
[Control Panel Drawings](https://github.com/orbital-reach/archive/blob/main/control-station/control-panel/box/control-panel-mechanical-drawings.pdf)
and [Control Panel Box CAD](https://github.com/orbital-reach/archive/tree/main/control-station/control-panel/box/cad).
