# Start here: what the exhibit is

Read this page first if you have never seen the Orbital Reach robot arm
exhibit. It describes what is in the trailer, what the students do there,
and the name this manual uses for each part. To look a name up later,
see [Words used in this manual](glossary.md).

## The exhibit in brief

A small **robot arm** works inside a closed box, the **enclosure**, in a
trailer. Students sit at a desk beside the box and steer the arm with a
game controller, a control panel, or controls drawn on a computer screen. The
outside of the box is black, so the students watch the arm through
cameras inside it, on one of the desk's two monitors.

A program on the desk's computer leads the students through
**missions**: short space-themed tasks, done in steps, on the real arm or
on a copy of it drawn on the screen. In one, students
pick up a rock from a crater on Mars and put it in a sample box. In
another, they stack the three parts of a moon base.

## What is in the trailer

### The enclosure, where the arm works

The enclosure is a box about 2½ feet (75 cm) across inside, with two
levels:

- **The upper level** is what the cameras show. The arm works here.
  Posters line the walls, and the floor is covered by a poster or by
  3D printed moon tiles. The things the arm picks up are called
  **payloads**. They hang from a wire rack under the ceiling, sit on the
  floor, or are fixed to the walls.
- **The lower level**, under the floor, holds the arm's base and the
  enclosure's electronics: the trailer's network box (the **router**)
  and three **smart plugs** that the station computer can switch on and
  off.

One wall is a **door** that swings open, and a switch on it tells the
computer whether it is shut. The lid lifts off. LED strips above the rack
light the inside, and the station can change their colour, for
example for a mission.

**The arm** stands up through a hole in the middle of the floor. It has
six **joints**: places where it bends or turns, each with its own motor.
On its end are a small camera, a small light (the **flashlight**) and a
**tool**: usually a **gripper**, a pair of jaws that open and close to
pick things up. A magnet or a laser scanner (the **lidar**) can go on
instead. See [Change the tool](operate/change-the-tool.md).

**The cameras:** the system is set up for six. One is on the arm's end,
one looks down from above, and one is in each of the four corners of the
ceiling.

The enclosure also has an **emergency stop** that cuts the power to
everything in the box, the arm included.

!!! check "To check"
    - [ ] Where the emergency stop is, and what it looks like (photo)
    - [ ] A photo of the whole trailer: the enclosure and the desk

### The desk, where the students sit

- **The station computer**: a desktop computer with **two monitors**, a
  keyboard, a mouse and speakers. It runs the whole exhibit.
- **The game controller**: a Logitech controller, like a games console's,
  plugged into the station computer.
- **The control panel**: a board of sticks, buttons, switches, lights and
  number displays, made for the exhibit.

All three can move the arm, and they all do the same things.

### Out of sight

- **The camera computer**: a second, smaller computer (a Raspberry Pi)
  that takes the corner cameras' pictures and sends them to the station
  computer. The cameras on the arm's end and overhead plug in at the arm
  instead.
- **The router** gives the trailer its own network. **There is no
  internet in the trailer**, and nothing in the exhibit needs it.
- **The smart plugs** let the station computer switch the arm, the camera
  computer and the lights on and off by themselves, so nobody has to
  reach into the box to do it.

## The station: the program that runs it all

In this manual, **the station** means the program on the station
computer. You open it by double-clicking the **Arm Station** icon on its
desktop. When it opens, it switches the arm and the camera computer on,
and opens two windows, one on each monitor:

- **The main window**: the missions, a 3D drawing of the arm (the **ARM
  VIEW**), the on-screen **CONTROLS** that move the arm, and the
  **MISSION LOG**, a strip of messages along the bottom.
- **The cameras window**: the pictures from the cameras.

![The main window](operate/images/ops-window.png){ .framed }

When a page here says "the station says...", it means a message in one of
these windows, usually in the MISSION LOG. [What's on the two
monitors](operate/the-screens.md) names every part of both windows.

## Two arms: the real one, and one on the screen

The station can move two arms: the **real arm** in the enclosure, and a
copy of it drawn on the screen. The copy is a **simulation**: a computer
model that moves like the real arm and has its own cameras, but exists
only on the screen.

When the station opens, the controls move the copy, so nothing students
do moves the real arm until a teacher switches to it. Ten of the thirteen
missions that come with the station are done on the copy only: their
rocks and moon base parts exist only in the simulation. See [The real arm
and the arm on the screen](operate/real-arm-and-screen-arm.md).

## A day with the exhibit

1. **Before the students arrive** (about 5 minutes): open the station,
   and wait about two minutes while it switches the arm on. See [Start
   the day](operate/start-the-day.md).
2. **For each group of students**: choose a mission and go through its
   steps with them. See [Run a mission](operate/run-a-mission.md).
3. **After the last group** (about 3 minutes): lower the arm into its
   resting position, then press **SHUT DOWN**, which switches the arm, the
   cameras and the lights off. See [End the day](operate/end-the-day.md).

Some buttons are for teachers only, and ask for a number code first, the
**station PIN**. See [The station PIN](operate/the-pin.md).

## Stay safe

!!! danger "Keep hands out of the enclosure while the arm is switched on"
    The arm moves by itself at times, for example when it is sent to its
    starting position with **GO HOME**. It can pinch.

- **STOP**, the big red button in the on-screen CONTROLS, holds the arm
  still. Press it again to let the arm move. On the game controller it is
  **B**.
- **Lower the arm before its power goes off.** Without power the arm goes
  limp, and if it is standing up it may fall and damage itself. **GO TO
  REST POSE** lowers it: see [End the day](operate/end-the-day.md).

## Where to go next

| If you want to... | Read |
|---|---|
| learn the buttons on the two monitors | [What's on the two monitors](operate/the-screens.md) |
| learn how the controls move the arm | [Move the arm](operate/control-the-arm.md) |
| get the exhibit ready for a class | [Start the day](operate/start-the-day.md) |
| choose missions for a class, and know what each teaches | [Teach](teach/index.md) |
| fix something that has gone wrong | [Fix & maintain](fix/index.md) |
| look up a word | [Words used in this manual](glossary.md) |
