# Orbital Reach Robot Arm: manual

The teachers' manual, as a website. Pages are Markdown files in `docs/`;
`zensical.toml` puts them together.

**To edit it:** [HOW-TO-EDIT.md](HOW-TO-EDIT.md) shows what to type for
text, pictures, boxes, tabs, new pages and new sections, with a picture of
each result.

## How to use the commands on this page

You do not need to understand them: copy each grey box whole and paste it.

1. Open a terminal: press **Ctrl+Alt+T**.
2. Copy the command (the copy button at the top right of the box).
3. Paste it into the terminal with **Ctrl+Shift+V**. Plain Ctrl+V does not
   work in a terminal.
4. Press **Enter**, and wait for a new line ending in `$`: that means it
   has finished.

If it asks for a password, type this computer's own password and press
Enter. Nothing shows while you type it; that is normal. **Ctrl+C** in the
terminal stops whatever is running.

These steps are for Ubuntu, which the station computer runs. On any other
computer, the easiest way to change a page is the **pencil** button at the
top right of that page on the website, which opens it in GitHub's editor.

## Set it up on your computer (once)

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

On the station computer, use [Put it on the station computer](#put-it-on-the-station-computer)
instead: it adds the desktop icon too.

## See it while you write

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
computer yet: see [Set it up on your computer](#set-it-up-on-your-computer-once).

## Make the offline copy

```bash
cd ~/arm_manual && scripts/install-offline.sh --build
```

That writes `site/`, a folder that opens with no internet: double-click
`site/index.html` in the `arm_manual` folder. This is the copy for the
station computer.

## Put it on the station computer

The trailer has no internet, so the station computer keeps its own copy,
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

## Publish it

The website is <https://orbital-reach.github.io/manual/>. Push to `main`
and GitHub rebuilds it by itself (`.github/workflows/docs.yml`); the repo's
Actions tab shows each build. [HOW-TO-EDIT.md](HOW-TO-EDIT.md), section 12,
shows how, step by step.

## Add a page

1. Make a `.md` file in the right section folder, e.g. `docs/fix/no-camera.md`.
2. Add it to `nav` in `zensical.toml`, under its section.
3. Paste photos straight into the page in VS Code (Ctrl+V, or drag with
   Shift held): it copies them into an `images/` folder beside the page
   and writes the link. This needs the `arm_manual` folder itself open in
   VS Code, for `.vscode/settings.json`.

## Boxes you can use

```markdown
!!! warning "Title"        yellow: be careful
!!! danger "Title"         red: can hurt someone or break something
!!! tip "Title"            green: a helpful hint
!!! photo "Photo needed"   a picture still has to go here
!!! check "To check"       something a person must confirm
```

The box's text goes on the lines under it, indented by 4 spaces.
