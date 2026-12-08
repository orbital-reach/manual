# Orbital Reach Robot Arm: manual

The teachers' manual for the Orbital Reach robot arm exhibit. This page
says how to read it, and how to change it.

## Read the manual

**On the website: <https://orbital-reach.github.io/manual/>.** It opens in
any browser, on a computer, a tablet or a phone, with nothing to install.

- The menu on the left lists every page. On a phone, the **☰** button at
  the top left opens it.
- **Search**, at the top, finds a word on any page.
- If you have never seen the exhibit, start with **Project Background**,
  near the top of the menu.

**At the exhibit, which has no internet:** the station computer keeps its
own copy. Double-click **Manual** on its desktop. Or choose **Open the
teachers' manual...** in the station's **Options** menu, at the top right
of the mission list.

**As one PDF file, to save or print:** the whole manual, with a contents
list:
[orbital-reach-manual.pdf](https://orbital-reach.github.io/manual/orbital-reach-manual.pdf)
(about 13 MB and 260 pages in December 2026). The manual's
[Offline Copy](https://orbital-reach.github.io/manual/read-offline.html)
page has it too.

**On your own computer, without internet:** download the whole manual
once, and read it from a folder after that.

1. Download
   [orbital-reach-manual.zip](https://orbital-reach.github.io/manual/orbital-reach-manual.zip)
   (about 90 MB in December 2026).
2. Unzip it, in your **Downloads** folder. **Windows:** right-click it,
   **Extract All...**, then **Extract**. **Mac:** double-click it.
   **Ubuntu:** right-click it, **Extract**.
3. Open the **orbital-reach-manual** folder that unzipping made, and
   double-click **index.html** in it (Windows may show it as **index**).

Neither updates itself: for the newest copy, delete the old one and
download it again. The manual's page
[Offline Copy](https://orbital-reach.github.io/manual/read-offline.html)
says the same.

**To suggest a change:** press the **pencil** button at the top right of
any page on the website. It opens the page in GitHub's editor, and needs a
free GitHub account. [HOW-TO-EDIT.md](HOW-TO-EDIT.md) shows what to type.

## Change the manual on your own computer

Pages are Markdown files in `docs/`; `zensical.toml` puts them together.
**To edit them:** [HOW-TO-EDIT.md](HOW-TO-EDIT.md) shows what to type for
text, pictures, boxes, tabs, new pages and new sections, with a picture of
each result.

**The sections marked (Ubuntu) are for Ubuntu only**, which the station
computer runs. On Windows, their commands work inside WSL's Ubuntu (open
**Ubuntu** from the Start menu, in place of Ctrl+Alt+T), not in Windows
itself. On a Mac they have not been tried. The pencil button needs none of
them.

### How to use the commands below (Ubuntu)

1. Open a terminal: press **Ctrl+Alt+T**.
2. Copy the command (the copy button at the top right of the box).
3. Paste it into the terminal with **Ctrl+Shift+V**. Plain Ctrl+V does not
   work in a terminal.
4. Press **Enter**, and wait for a new line ending in `$`: that means it
   has finished.

If it asks for a password, type this computer's own password and press
Enter. Nothing shows while you type it; that is normal. **Ctrl+C** in the
terminal stops whatever is running.

### Set it up on your computer, once (Ubuntu)

Needs internet. First, the two programs it needs:

```bash
sudo apt update && sudo apt install -y git python3-venv
```

Then the manual itself. This puts it in a folder called `arm_manual` in
your Home folder, installs the program that builds it, and builds it
once. It ends with a line starting `built`:

```bash
git clone https://github.com/orbital-reach/manual.git ~/arm_manual && ~/arm_manual/scripts/install-offline.sh --build
```

On the station computer, use [Put it on the station computer](#put-it-on-the-station-computer-ubuntu)
instead: it adds the desktop icon too.

**To send changes to GitHub from a terminal** (`git push`, and
`scripts/parts.py publish`), sign this computer in to GitHub once.
GitHub does not take your password there. This installs GitHub's own
program, `gh`, and signs in with it: it shows a one-time code, opens
GitHub in the browser, and asks for the code there. Press **Enter** at
each question it asks:

```bash
sudo apt install -y gh && gh auth login --hostname github.com --git-protocol https --web && gh auth setup-git
```

Sign in with an account that may change the manual: a member of
`orbital-reach`
([GitHub Organization](https://orbital-reach.github.io/manual/software/index.html#github-organization)).
VS Code's **Sync Changes** button signs in by itself, and needs none of
this.

> **Not yet tried.** Nobody has signed in this way for this manual yet.
> If what it shows differs from the above, GitHub's own page for it is
> [gh auth login](https://cli.github.com/manual/gh_auth_login).

### See it while you write (Ubuntu)

```bash
cd ~/arm_manual && env -u PYTHONPATH .venv/bin/zensical serve
```

Then open <http://localhost:8000> in a browser. The page reloads each time
you save a file. To stop it, click in the terminal and press **Ctrl+C**.

If it says `Address already in use`, something else has that address (on
the station computer, the block coding). Use this instead, and open
<http://localhost:8001>:

```bash
cd ~/arm_manual && env -u PYTHONPATH .venv/bin/zensical serve -a localhost:8001
```

If it says `No such file or directory`, the manual is not set up on this
computer yet: see [Set it up on your computer](#set-it-up-on-your-computer-once-ubuntu).

### Build the offline copy (Ubuntu)

```bash
cd ~/arm_manual && scripts/install-offline.sh --build
```

That writes `site/`, a folder that opens with no internet: double-click
`site/index.html` in the `arm_manual` folder. This is the copy for the
station computer. (The zip to download and the PDF are made by GitHub,
each time it rebuilds the website: `.github/workflows/docs.yml`. This
copy fetches the PDF from the website.)

### Put it on the station computer (Ubuntu)

The exhibit has no internet, so the station computer keeps its own copy,
opened from a **Manual** icon on its desktop. Once, while that computer has
internet, paste these two, one after the other:

```bash
sudo apt update && sudo apt install -y git python3-venv
```

```bash
git clone https://github.com/orbital-reach/manual.git ~/arm_manual && ~/arm_manual/scripts/install-offline.sh
```

That builds the copy and installs the icon. If its last line says to
right-click the icon, do that: right-click **Manual** on the desktop and
choose **Allow Launching**.

To bring the copy up to date later (needs internet):

```bash
cd ~/arm_manual && git pull && scripts/install-offline.sh --build
```

Keep the folder where these commands put it. In a hidden folder (a name
starting with a dot) Firefox cannot open its pages, and the script
refuses.

### Publish it

The website is <https://orbital-reach.github.io/manual/>. Push to `main`
and GitHub rebuilds it by itself (`.github/workflows/docs.yml`); the repo's
Actions tab shows each build. [HOW-TO-EDIT.md](HOW-TO-EDIT.md), section 12,
shows how, step by step.

### Add a page

1. Make a `.md` file in the right section folder, e.g. `docs/fix/no-camera.md`.
2. Add it to `nav` in `zensical.toml`, under its section.
3. Paste photos straight into the page in VS Code (Ctrl+V, or drag with
   Shift held): it copies them into an `images/` folder beside the page
   and writes the link. This needs the `arm_manual` folder itself open in
   VS Code, for `.vscode/settings.json`.

### Boxes you can use

```markdown
!!! warning "Title"        yellow: be careful
!!! danger "Title"         red: can hurt someone or break something
!!! tip "Title"            green: a helpful hint
!!! photo "Photo needed"   a picture still has to go here
!!! check "To check"       something a person must confirm
```

The box's text goes on the lines under it, indented by 4 spaces.
