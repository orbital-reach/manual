---
# title: the part's name, at the top of its page and in the Parts list.
# description: one line about it, for the Parts list.
title: "Satellite payload"
description: "A simple satellite for the arm to capture: a box body with a dish and a steel-washer target for the magnet, and two plug-in solar wings. The team's own design."
---

# Satellite payload

![](image23.png){ width="300" }
![](image24.png){ width="300" }

A simplified satellite made as a payload for the arm: a box-shaped body (the "bus") with a small dish antenna on one side and sockets for two solar wings. It stands in for capturing a free-flying satellite.

## Download

<!-- parts:files: scripts/parts.py writes this table from the files in this folder. Anything between these two lines is replaced. -->
| File | Use it to | Size |
|---|---|---|
| [`satellite_bus.stl`](satellite_bus.stl) | 3D print it (in any slicer: Cura, PrusaSlicer, Bambu Studio) | 239 KB |
| [`satellite_solar_wing_print2.stl`](satellite_solar_wing_print2.stl) | 3D print it (in any slicer: Cura, PrusaSlicer, Bambu Studio) | 8 KB |
<!-- /parts:files -->

## How to use it

The top of the bus has a built-in steel-washer target, so the electromagnet end effector can pick it up, and the gripper can grab the top of the bus between the wings.

!!! check "To fill in"
    - [ ] Where it goes in the enclosure: on the floor, hanging from the ceiling rack, or on a wall
    - [ ] Which tool picks it up: flexible gripper, adaptive gripper, or magnet
    - [ ] Which missions use it

## How to make it

| | |
|---|---|
| Size | Bus 36 x 45 x 48 mm; each wing 65 x 30 x 5 mm. About 146 mm wide with both wings plugged in. |
| Material and infill | PLA, 10% infill (recommended) |
| Colour | Black |

Print the solar wing twice, one for each socket.

!!! check "To fill in"
    - [ ] Layer height, and whether it needs supports
    - [ ] Its weight, measured on a printed one
    - [ ] Anything added after printing: a magnet, a steel washer, a tag

## Its tag on the station

The station knows this part as **tag 486**: scanned on a camera tile, it opens a card about it. To print the tag, or change its card: **Options**, then **Objects and tags...** (needs the PIN), then **SAVE TAG AS...**. Stick it on a flat face.

## Where it comes from

The Orbital Reach team. Made by `payloads/make_payloads.py`, not a download.
