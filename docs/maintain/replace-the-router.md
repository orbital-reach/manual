# Router Replacement

The exhibit has its own **router**. The station computer, the camera
computer and the arm are cabled to it, and the smart plugs and the lights
board join its Wi-Fi. It has no internet, and needs none. A new router (or
the old one, reset with its button) is set up by hand, on its own settings
page, from the **Router Settings** in the exhibit's password list: its
address, its Wi-Fi's name and password, and the rest are there, not on
this public website.

**About an hour.** You need: the new router, the exhibit's password list
(open on a phone or a computer with internet), and the station computer.

!!! warning "Not yet tried"
    Nobody has replaced the router with this page yet, and the times on
    it are estimates. If anything differs from this page, stop there, and
    see
    [Getting Help](../fix/index.md#when-to-call-for-help).

!!! danger "Buy the same kind"
    A **TP-Link Archer** router; its model is in the password list, and
    on the label underneath the old one. Another router with 2.4 GHz Wi-Fi
    and a settings page can be set up the same way, but its menus differ.

## Router Connections

| Socket on the router | Cord | Other end |
|---|---|---|
| Power | its power supply | the surge protector in the bottom of the enclosure |
| Its numbered (LAN) sockets | three network cables | the station computer's USB network adapter, the camera computer, and the arm |
| Its **internet** (WAN) socket | nothing | |

More: [Power and Network](../hardware/power-and-network.md#network).
Photograph the old router's back before you unplug anything.

## Before You Start

The camera computer must hold its own network address before the router
changes, or the station loses the cameras. With the station closed, run
the camera computer's set-up program once:
[Camera Computer Replacement](replace-the-camera-computer.md#run-the-set-up-program).
If it says **READY**, go on.

## Setting Up the New Router

1. Plug in the new router's power, and the three network cables into its
   numbered sockets. Leave its internet socket empty.
2. On the station computer, open **Firefox** and type the router's address
   from the password list into the address bar. If the page does not
   open, try `tplinkwifi.net`.
3. It asks for a **new admin password**. Choose one, and write it in the
   password list.
4. If it offers a quick setup that asks how it connects to the internet,
   skip it: the exhibit has no internet.
5. Set everything in the **Router Settings** table in the password list.
   Two matter most:
    - **The Wi-Fi's name and password must be exactly the old ones.** The
      smart plugs and the lights board remember them, and join nothing
      else.
    - **The address reservation for the lights board**, so the station
      finds it where it looks.
6. Save, and let the router restart if it asks to.

## Checking Everything Reconnected

Wait two minutes after the router restarts. Then, on the station computer,
with the station closed, run each of these checks in turn (Ctrl+Alt+T,
paste with Ctrl+Shift+V, Enter: [Terminal Commands](type-a-command.md)).
Each should end with **READY**:

```bash
~/arm_ws/scripts/new_station_setup.py --check
```

```bash
~/arm_ws/scripts/new_plug_setup.py --check
```

```bash
~/arm_ws/scripts/new_board_setup.py --check
```

```bash
~/arm_ws/scripts/new_camera_pi_setup.py --check
```

If a smart plug does not answer, unplug it, wait 10 seconds, and plug it
back in: it may still be waiting for the old router. If the lights board
does not answer, check its reservation in the router's settings.

## Engineering Notes

What each address and setting is for is in the code's
`docs/password-list.md`, "Router settings", the template the password
list was made from.
