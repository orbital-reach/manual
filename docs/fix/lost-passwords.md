# Lost Passwords

The exhibit's passwords, its station kit's passphrase, and its router's
settings are in the **exhibit's password list**: a private page on GitHub,
<https://github.com/orbital-reach/passwords>. The station kit itself is
kept beside it, under its **Releases**. It opens only for the people given
it, signed in to GitHub ([GitHub Access](../maintain/github-access.md)).
None of it is on this public website. To change a
line: open the list, press the **pencil** button above it, change the
line, and press **Commit changes**.

If the list cannot be opened, every one of them can be got back or
replaced by someone at the exhibit. This page says how.

!!! warning "Not yet tried"
    The steps on this page have not been followed with the real exhibit.
    If anything differs from this page, stop there, and see
    [Getting Help](index.md#when-to-call-for-help).

## Each Password

| Lost | Needed for | Get it back |
|---|---|---|
| **The station computer's password** | the set-up programs on these pages; the station itself never asks | [Station Computer Password](#station-computer-password), below |
| **The station PIN** | the station's PIN-protected buttons | [Lost PIN](../operate/the-pin.md#lost-pin) |
| **The Wi-Fi's name and password** | a new router; pairing a smart plug | the station computer keeps them: [Wi-Fi Password](#wi-fi-password), below |
| **The router's admin password** | changing the router's settings | hold its reset button, then set it up again: [Router Replacement](../maintain/replace-the-router.md) |
| **The station kit's passphrase** | opening the kit, only on a new disk | make a new kit at once, with a new passphrase: [Station Kit](../maintain/replace-the-station-computer.md#station-kit) |
| **The station kit** (under the list's **Releases**) | the same | the same: make a new kit |
| **The camera computer's password** | its set-up program | a new card, with a new password: [Camera Computer Replacement](../maintain/replace-the-camera-computer.md#new-card) |
| **The control panel computer's password** | its set-up program | a new card, with a new password: [Control Panel Computer Replacement](../maintain/replace-the-panel-computer.md#new-card) |
| **The arm's password** | Arm Replacement | Elephant Robotics' instructions, in the arm's box |
| **The organization's own GitHub account's password** | signing in to GitHub as the exhibit's owner, and opening this list | **Forgot password?** at <https://github.com/login>, which emails its Gmail address ([The Organization's Own Account](../maintain/github-access.md#organization-account)) |
| **Its Gmail account's password** | the same, and that account's password resets | **Forgot password?** on Google's sign-in page, which asks for its recovery phone |
| **A smart plug's pairing code** | pairing it again | printed on the plug and on its box. With neither, the plug can never be paired again: buy a new one ([Smart Plug Replacement](../maintain/replace-a-smart-plug.md)) |

Whatever you get back or change, write it in the password list the same day.

## Station Computer Password { #station-computer-password }

The station computer logs in by itself, so it runs without its password.
To set a new one, use Ubuntu's recovery screen:

1. Restart the station computer. As the Dell logo goes, press **Esc**,
   again if no menu appears. A menu appears.
2. Choose **Advanced options for Ubuntu**, then the line ending
   **(recovery mode)**, with the arrow keys and **Enter**.
3. In the menu that appears, choose **root**, then press **Enter** again.
   A line ending in **#** appears.
4. Type these, each followed by **Enter**. The second asks for the new
   password twice; nothing shows while you type.

    ```bash
    mount -o remount,rw /
    passwd orbitalreach
    reboot
    ```

5. Write the new password in the password list.

## Wi-Fi Password { #wi-fi-password }

The station computer keeps the Wi-Fi's name and password for the lights
board. To read them, press **Ctrl+Alt+T**, paste this with
**Ctrl+Shift+V**, and press **Enter**:

```bash
grep wifi_ ~/arm_ws/firmware/led_strips/secrets.yaml
```

It prints two lines, `wifi_ssid` (the name) and `wifi_password`.
