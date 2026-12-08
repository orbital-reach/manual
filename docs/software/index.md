# Software Docs

For whoever looks after the station computer, or works on the code next.
The station runs on **ROS 2 Jazzy**, on **Ubuntu 24.04**, and is written
mostly in Python.

## Computers and Their Roles

| Computer | Runs |
|---|---|
| **Station computer** | The station: its two windows, the 3D ARM VIEW, the software that moves the arm, and the simulation behind the arm on the screen. |
| **Camera computer** | The cameras: it captures their pictures and sends them to the station computer over the exhibit's own network. |
| **The arm's own computer** | The arm maker's own software, which talks to the motors. Nothing of the project's is installed on it: the station sends it a small relay program each time it connects, and the relay writes no file there. The lidar, and the board for the flashlight, magnet and door switch, are plugged into it. |
| **Lights board** | A small controller (an ESP32) for the room's LED strips, with its own web page. |
| **Smart plugs** | Switched by the station computer, over Wi-Fi. |
| **Control panel** | A small computer of its own, which reads the panel's sticks and switches. Still being built. |

## Station Data Folders

| Folder on the station computer | Holds |
|---|---|
| `~/.local/share/arm_station` | missions, songs, tagged objects, high scores |
| `~/.config/arm_station` | the station's settings: this computer's network set-up, the tool fitted, the scan choices, the PIN |

Copy both when you back the station up, or move it to a new computer.
Neither is in the code repository. Both are hidden folders (their names
start with a dot).

**Make a backup.** With the station closed, paste this into a terminal
(**Ctrl+Alt+T**, then **Ctrl+Shift+V**, then **Enter**:
[Terminal Commands](../maintain/type-a-command.md)). It puts both
folders into one file, `station-backup.tar.gz`, in the Home folder, and
its last line shows the file. Copy that file to a USB stick.

```bash
cd ~ && tar czf ~/station-backup.tar.gz .local/share/arm_station .config/arm_station && ls -lh ~/station-backup.tar.gz
```

**Put a backup back**, on the same computer or a new one: copy
`station-backup.tar.gz` into the Home folder, close the station, and paste
this. It replaces those two folders' files with the backup's:

```bash
cd ~ && tar xzf ~/station-backup.tar.gz
```

On a new computer, check `~/.config/arm_station/ros.env` afterwards (step
5 below): it holds the old computer's network set-up.

## Fresh Computer Setup { #set-up-a-computer-from-scratch }

To replace the station computer itself, with its settings, missions and
keys, follow [Station Computer Replacement](../maintain/replace-the-station-computer.md)
instead: its kit and programs do all of this. The steps below set up a
spare computer as a station of its own.

Paste each command into a terminal (**Ctrl+Alt+T**, then
**Ctrl+Shift+V**, then **Enter**:
[Terminal Commands](../maintain/type-a-command.md)), and wait for
it to finish before the next. A command that asks for a password wants
this computer's own.

1. Install **Ubuntu 24.04**, and connect the computer to the internet.
2. Install git, the program that fetches the code:

    ```bash
    sudo apt update && sudo apt install -y git
    ```

3. Get the code into `~/arm_ws`:

    ```bash
    git clone https://github.com/orbital-reach/code.git ~/arm_ws
    ```

    It needs no GitHub account: the code is public.

4. Install everything the station needs, and build it:

    ```bash
    ~/arm_ws/scripts/bootstrap.sh
    ```

    It adds ROS 2, installs everything the station needs, and builds it.
    It picks what to install from the computer: everything, the simulation
    included, on an ordinary PC; less on a Raspberry Pi. It is safe to run
    again. Its last lines say what to do next.

5. Write this computer's settings into `~/.config/arm_station/ros.env`.
   The values (network, the arm, the plugs) are in the engineering notes,
   not on this public website.
6. Check everything. This starts nothing:

    ```bash
    ~/arm_ws/scripts/run_station.sh --check
    ```

7. Put the station's icon on the desktop and in the menu:

    ```bash
    ~/arm_ws/scripts/run_station.sh --install-launcher
    ```

The camera computer has its own steps: see
[Camera Computer Replacement](../maintain/replace-the-camera-computer.md),
and the engineering notes' camera runbook.

## From Controls to Arm

```text
on-screen controls ─┐
game controller ────┤
control panel ──────┼──▶ one topic, /joy ──▶ arm_teleop ──▶ controllers ──▶ the real arm
block code ─────────┘                                                    or the arm on the screen
```

Every way of controlling the arm sends the same message on the same
topic, `/joy`, as if it were a game controller. `arm_teleop` turns that
into the arm's motion, keeping the arm inside its invisible walls. That is
why a new kind of controller can be added without changing anything
after it.

The real arm and the arm on the screen are the same control software with
a different last step. On the screen, a simulation (Gazebo) follows the
arm and draws the cameras window's SIMULATION views, with each mission's
scene.

## Code Packages

The code is one ROS 2 workspace, `~/arm_ws`, in ten packages:

| Package | What it holds |
|---|---|
| `arm_station` | the station's windows: missions, controls, cameras, sound, lights, power, block code |
| `arm_teleop` | turns `/joy` into arm motion: the walls, home and rest, assisted mode, the lidar's scan |
| `arm_hardware` | the drivers for real devices: the arm, the magnet, the flashlight board, the lidar's link |
| `arm_bringup` | the launch files that start the control software |
| `arm_description` | the arm's 3D model, with each tool |
| `arm_gazebo` | the simulation, and the missions' scenes |
| `arm_lidar` | the lidar's driver, and the 3D picture built from its scans |
| `arm_vision` | finds the printed tags in the camera pictures |
| `arm_interfaces` | the project's own ROS message types |
| `arm_moveit_config` | MoveIt's set-up for the arm |

### Code Rules

- `/joy` is the only way anything drives the arm.
- The station's windows never touch hardware. They ask, and a separate
  program owns each device.
- Nothing the station writes goes under `install/`: a rebuild erases it.
- The windows can run with no screen at all, so nearly everything can be
  tested on its own.

## Code Repository { #code-repository }

The code, and the engineering notes below, are in one repository:
<https://github.com/orbital-reach/code>, in the
[GitHub Organization](#github-organization) below. Step 3 of
[Fresh Computer Setup](#set-up-a-computer-from-scratch) fetches it.

## Engineering Notes

The project's own notes are kept with the code, in its `docs/` folder.
They are written for whoever works on the code, and they record what was
measured, what was decided, and what went wrong. Start with:

| File | For |
|---|---|
| `CLAUDE.md` | an overview of the project, and the traps already met |
| `docs/station-roadmap.md` | what is done, and what is next |
| `docs/station-contracts.md` | the fixed seams between the parts |
| `docs/station-decisions.md` | each decision, what was rejected, and why |
| `docs/station-gui-testing.md` | how to test the station's windows |

Most of the files there start with a **STATUS** line, saying whether what
they say was measured or is still only planned.

## Manual Repository

This manual is its own small repository, in Markdown:
<https://github.com/orbital-reach/manual>. Its
[README](https://github.com/orbital-reach/manual#readme) says how to set
it up on a computer, preview it, and publish it, and its
[HOW-TO-EDIT](https://github.com/orbital-reach/manual/blob/main/HOW-TO-EDIT.md)
shows how to change a page.

## GitHub Organization { #github-organization }

The code and this manual belong to one GitHub organization,
**orbital-reach**: <https://github.com/orbital-reach>. Anyone can read and
download both, with no account. Its third repository, **passwords**, is
private: it is the exhibit's password list
([Lost Passwords](../fix/lost-passwords.md)), and it opens only for the
people its owners give it to.

**Anyone with a free GitHub account** can suggest a change: a fix to a
page ([Sharing a Fix](../fix/index.md#sharing-a-fix)), or a part's files
([Adding a Part](../reproduce/add-a-part.md#using-a-web-browser)). GitHub
turns each into a **pull request**, which waits for an owner.

**The organization's owners** look after it:

- **Suggestions:** on the repository's page, **Pull requests**, then the
  request. **Files changed** shows what it changes, and **Merge pull
  request** accepts it. In this manual's repository, that puts it on the
  website.
- **People who may change things directly:** an owner invites them as
  members, with GitHub's own steps:
  [Inviting users to join your organization](https://docs.github.com/en/organizations/managing-membership-in-your-organization/inviting-users-to-join-your-organization).
- **The password list:** give it to whoever looks after the exhibit, in
  the passwords repository's **Settings**, **Collaborators and teams**,
  and keep at least two people on it. Members of the organization who are
  not given it may still see it unless the organization's **Settings**,
  **Member privileges**, **Base permissions** says **No permission**.
- **Handing it on:** make the new person an owner, with GitHub's own
  steps:
  [Maintaining ownership continuity for your organization](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/maintaining-ownership-continuity-for-your-organization).
  The repositories stay where they are, and their addresses do not
  change. Keep at least two owners, so that one lost account does not
  lock everyone out.
