# Room Lighting

LED strips light the inside of the enclosure, five on its ceiling and
one on its floor, and the station chooses how they look: one lighting
while no mission is open, and a lighting for each mission that has one
of its own. They switch off with the rest of the exhibit at the end of
the day.

!!! check "To check: draft written by Claude from the station's code"
    The station's lighting has been tested in its code, but these steps
    have not been followed on the room's lights. Before teachers use this
    page:

    - [ ] Choose a lighting in **Options**, **Lighting between missions...**,
          press **SAVE**, and see the room change
    - [ ] Press **TEST LIGHTS** in that window, then **CANCEL**: the room
          goes back to what it was
    - [ ] Give a mission its own lighting, open the mission, and see the
          room change; go back to the mission list, and see the lighting
          between missions come back
    - [ ] Press **TEST LIGHTS** on a mission's page: what shows, and when
          do the lights go back?
    - [ ] Switch 4 off: the room goes dark; on: the lighting comes back
    - [ ] Each colour square looks like its name on the strips
    - [ ] **Blink** and **Smooth fade** look as this page says
    - [ ] The picture below matches the window on the station computer

## Switching the Lights Off { #lights-off }

- **Switch 4, LIGHTS**, on the control panel: off puts the room dark,
  whatever the station or the mission asks for, and **TEST LIGHTS** too.
  Switch it on again and the lighting comes back. Light **H** beside it is
  steady once the lights' controller answers. See
  [Control Panel](control-panel.md#systems).
- **SHUT DOWN**, at the end of the day, switches the lights' power off
  after the arm and the camera computer. See
  [Daily Shutdown](end-the-day.md). The station switches them on again
  when it starts.

## Lighting Schedule

| Lighting | When it shows | Where you set it |
|---|---|---|
| **The lighting between missions** | when the station starts, and whenever a mission closes | Options, **Lighting between missions...**: [below](#choosing-the-lighting-between-missions) |
| **A mission's lighting** | from the moment its mission opens until it closes, its finished page included | the mission's own page: [Mission Editing](make-a-mission.md#music-lighting-and-path) |
| **The usual dim white** | between missions until a lighting is chosen there, and during any mission with no lighting of its own | nothing to set |
| **TEST LIGHTS** | when someone presses it, until its window or mission page closes | the same places, before saving: [below](#lighting-settings) |
| **Dark** | while switch 4 is off | the control panel: [above](#lights-off) |

A mission with no lighting of its own shows the usual dim white, not the
lighting between missions, in the same way as a mission with no song of its own
is silent.

## Choosing the Lighting Between Missions

**You need:** the station PIN.

1. In the mission list, press **Options**, then **Lighting between
   missions...** It asks for the PIN.

    ![The Lighting between missions window](images/lighting-window.png){ .framed width="560" }

2. Tick **Choose the lighting between missions**.
3. Choose a colour and a brightness: [Lighting Settings](#lighting-settings).
4. Press **TEST LIGHTS** to see it on the room's lights.
5. Press **SAVE**. The message strip under the mission list says **The new
   lighting now shows between missions.**, and the room changes straight
   away, unless a mission is open.

To go back to the usual dim white, untick **Choose the lighting between
missions** and press **SAVE**. **CANCEL** keeps the lighting as it was,
and puts the room back if **TEST LIGHTS** changed it.

## Lighting Settings

A mission's page and the **Lighting between missions** window have the same
settings.

- **Same for all strips**, ticked, sets every strip at once, in the row
  called **All strips**. Untick it to get a row for each strip, and set
  each on its own. The strips' names are this station's own, and may not
  match the picture above.
- **Colour:** click a square (white, red, orange, yellow, green, teal,
  blue, purple or pink: point at one to see its name), or **Custom...**
  for any other. The square beside the row's name shows the colour chosen.
  Colours look a little different on the strips than on the screen, so
  check with **TEST LIGHTS**.
- **Brightness:** 0 % to 100 %. 0 % is off.
- **Blink** makes the strips flash. The box beside it is how long one flash
  takes, on and off together: from half a second to ten seconds. It cannot
  go faster than half a second, because fast flashing can bring on
  seizures in people with photosensitive epilepsy.
- **Smooth fade**, with **Blink** ticked, fades the strips up and down
  instead of switching them on and off.
- **TEST LIGHTS** shows the settings on the room's lights straight away,
  before you save.

**This station has no LED strips set up** means the station computer has
no lights to change. A mission's lighting is still saved, and shows on a
station that has strips. **TEST LIGHTS** is not shown.

## Lights Not Changing { #lights-not-changing }

- **Switch 4** on the control panel may be off: see [above](#lights-off).
- **NO CONTACT WITH THE LIGHTS** in the MISSION LOG: the lights board may
  have no power, or may have dropped off the exhibit's Wi-Fi. Check its
  plug: **LIGHTS CONNECTED** shows by itself once the station can reach
  the lights again. See [MISSION LOG Messages](../fix/messages.md#network).
- The lights' smart plug stays off after a power cut, until the station
  starts. With the station closed, the **Power Switches** icon switches it
  on: **ROOM LIGHTS**, **TURN ON**. See
  [Power Switches Icon](../maintain/power-switches.md).
- **One strip stays dark, or shows the wrong colour,** while the others
  change: test it from its decoder alone, as on
  [Room Lights Wiring](../hardware/room-lights-wiring.md#strip-test).
