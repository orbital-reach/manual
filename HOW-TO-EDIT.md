# How to edit the manual

The manual is a website built from plain text files. Each page is a
Markdown file in `docs/`: ordinary text, with a few symbols for bold,
headings, pictures and the rest. A program called Zensical turns those
files into the website. `zensical.toml` holds the settings, including the
menu on the left.

This guide shows **what to type** and **what you get** for every common
change. The pictures are screenshots of this manual's own website, built
from the exact text shown above each one.

**Contents**

1. [Open it and watch your changes live](#1-open-it-and-watch-your-changes-live)
2. [Where everything is](#2-where-everything-is)
3. [Text: headings, bold, lists, links](#3-text-headings-bold-lists-links)
4. [Tables](#4-tables)
5. [Coloured boxes](#5-coloured-boxes)
6. [Boxes that fold open](#6-boxes-that-fold-open)
7. [Tabs inside a page](#7-tabs-inside-a-page)
8. [Keys, icons, checklists and commands](#8-keys-icons-checklists-and-commands)
9. [Pictures](#9-pictures)
10. [Add a new page](#10-add-a-new-page)
11. [Add a new section to the menu](#11-add-a-new-section-to-the-menu)
12. [Put your changes on the website](#12-put-your-changes-on-the-website)
13. [When something looks wrong](#13-when-something-looks-wrong)

---

## 1. Open it and watch your changes live

**Ubuntu only:** this section's steps are for Ubuntu, which the station
computer runs (on Windows, they work inside WSL's Ubuntu). On any other
computer, change a page with the pencil button instead: section 12.

**The first time on a computer**, set the manual up as the
[README](README.md#set-it-up-on-your-computer-once-ubuntu) says (two
commands to paste), and install VS Code from
<https://code.visualstudio.com>. Then, each time:

1. In VS Code: **File → Open Folder…**, open **Home**, and choose the
   `arm_manual` folder. Open that folder itself, not a folder around it:
   the picture settings in section 9 only work this way.
2. Open a terminal in VS Code (**Terminal → New Terminal**). Copy this,
   paste it into the terminal with **Ctrl+Shift+V**, and press **Enter**:

   ```bash
   cd ~/arm_manual && env -u PYTHONPATH .venv/bin/zensical serve
   ```

3. Open <http://localhost:8000> in a browser. Put the browser beside VS
   Code.
4. Edit a page and save it (**Ctrl+S**). The browser shows the change
   by itself a few seconds later. Menu changes show up too, with no
   restart.
5. When you are done, click in the terminal and press **Ctrl+C**.

The terminal also prints a **warning** when a link points to a page that
does not exist. Keep an eye on it.

> **`No such file or directory`?** The program that builds the manual is
> not installed on this computer yet. Paste this once (it needs internet),
> then step 2's command again:
>
> ```bash
> cd ~/arm_manual && scripts/install-offline.sh --build
> ```
>
> **`Error: Address already in use (os error 98)`** means another program is
> using the address. On a computer running the station, the block coding
> (`block_bridge`) needs it. Use this instead, then open
> <http://localhost:8001>:
>
> ```bash
> cd ~/arm_manual && env -u PYTHONPATH .venv/bin/zensical serve -a localhost:8001
> ```

VS Code's own Markdown preview (Ctrl+Shift+V) does not know about the boxes,
tabs or picture options below, so check the look in the browser.

---

## 2. Where everything is

```
arm_manual/
├── zensical.toml              settings, and the menu on the left (nav)
├── HOW-TO-EDIT.md             this guide
└── docs/                      every page of the website
    ├── index.md               the Home page
    ├── operate/               one folder per section
    │   ├── index.md           the section's front page
    │   ├── start-the-day.md   a page
    │   └── images/            that section's pictures
    ├── fix/
    ├── teach/
    ├── stylesheets/extra.css  the manual's own looks: the photo and check
    │                          boxes, the frame around pictures, and the
    │                          sections' arrows and numbers
    └── javascripts/sections.js  numbers each page's sections and makes
                               them fold (section 3)
```

Three things to remember:

- **A page is a `.md` file** in `docs/`.
- **The menu is the `nav` list** in `zensical.toml`.
- **Pictures go in the `images/` folder** next to the page.

**To find the file for a page you're looking at:** the web address gives
the file's path. `…/manual/operate/start-the-day.html` comes from
`docs/operate/start-the-day.md`. In VS Code, **Ctrl+P** and a few letters of
the name opens it. The **pencil** button at the top right of every page
opens that page's file on GitHub. That's handy for a quick text fix from
any browser.

---

## 3. Text: headings, bold, lists, links

**Type this:**

```markdown
## Before the students arrive

Double-click **Arm Station** on the desktop. Then wait: the arm takes
*a few minutes* to wake up.

These two lines are one paragraph,
because there is no blank line between them.

A blank line starts a new paragraph.

### Check these

- the gripper is empty
- nothing is left in the enclosure

### Then, in order

1. Wait for the arm to stop moving.
2. Press **GO HOME**.
3. Start the first mission.

Stuck? See [Station Restart](../maintain/restart-the-station.md).
```

**You get:**

![Headings, bold, italic, a list, numbered steps and a link](how-to-edit/text.png)

The rule that matters most: **put a blank line between things.** Between
paragraphs, before and after a list, and before and after a heading. A
single Enter does *not* start a new line on the website.

| You want | Type |
|---|---|
| **bold** | `**bold**` |
| *italic* | `*italic*` |
| the page's title (once, on the first line) | `# Title` |
| a heading | `## Heading` (no number: the website adds it) |
| a smaller heading under it | `### Smaller heading` |
| a bullet point | `- item` |
| a numbered step | `1. step` (the numbers count themselves) |
| a link to another page | `[Daily Startup](start-the-day.md)` |
| a link to a page in another section | `[Station Restart](../maintain/restart-the-station.md)` |
| a link to one heading on a page | `[step 3](start-the-day.md#connecting-the-real-arm)` |
| a link to a website | `[GitHub](https://github.com)` |

**Links** point at the `.md` file, starting from the folder of the page
you are writing in: the same folder needs just the name, and `../` steps
up one folder into another section. While you type a link, VS Code suggests
file names.

**For a link to one heading**, the part after `#` is that heading's name.
On the website, click the **¶** beside the heading (point at the heading if
you can't see it). The address bar then ends in the part you need
(`#connect-the-real-arm`). The number in front of a heading is not part of
its name.

The `##` headings are what the **On this page** list on the right of each
page shows.

**Headings number and fold themselves.** On a page with two or more `##`
headings, the website numbers them 1, 2, 3, and gives each `###` under one
a letter: 2a, 2b. The **On this page** list shows the same numbers. Click
a heading to fold its section away, and click it again to open it. Every
section starts open, and printing a page prints all of it.

![Daily Startup: section 2 folded away, and the numbers in the On this page list](how-to-edit/sections.png)

- **Don't type the numbers.** Add, move or delete a heading and the rest
  renumber themselves. A page with only one `##` heading gets none.
- **Put the sections in the order a reader needs them**: what they come
  for most often first (on Music and Sound, the volume, before how to add
  a song), with related sections side by side, and reference tables last.
  Steps that happen in an order stay in that order.
- **To turn the numbers off on one page**, where they would be mixed up
  with numbers of its own (the control panel page, whose parts are
  numbered 1-25 and lettered A-M), add `{ .no-section-numbers }` to the
  end of the title line. Its sections still fold.

  ```markdown
  # Control Panel { .no-section-numbers }
  ```

---

## 4. Tables

**Type this:**

```markdown
| It says | What to do |
|---|---|
| **ARM AT THE INVISIBLE WALL** | Steer the arm back the way it came. |
| A red message | Tap it to read what it means. |
```

**You get:**

![A two-column table](how-to-edit/table.png)

- The first row is the header. The `|---|---|` line under it is required:
  one `---` per column.
- **Leave a blank line above the table**, or it comes out as one line of
  text full of `|` characters.
- The columns do not need to line up in the file.

---

## 5. Coloured boxes

**Type this:**

```markdown
!!! note "Note"
    Something worth knowing.

!!! tip "Tip"
    A helpful hint.

!!! warning "Warning"
    Be careful here.

!!! danger "Danger"
    This can hurt someone or break something.

!!! photo "Photo needed: the station's desktop"
    A spot where a picture still has to go.

!!! check "To check"
    - [ ] Something a person must confirm
```

**You get:**

![Six boxes: note, tip, warning, danger, photo needed, to check](how-to-edit/boxes.png)

- The words in quotes are the box's title. Write whatever fits.
- **Everything inside the box is pushed in by 4 spaces.** A line that is
  not pushed in falls out under the box, and the box is left empty.
- **photo** and **check** are this manual's own. Use them while a page is
  unfinished, and take them out once it is done.
- Other types that work: `info`, `example`, `question`, `success`,
  `failure`.

---

## 6. Boxes that fold open

For a long explanation that most readers can skip.

**Type this:**

```markdown
??? note "Why does the arm go home first? (click me)"
    This text stays hidden until someone clicks the title.

???+ tip "This one starts open"
    The + after the question marks opens it when the page loads.
```

**You get:**

![A closed box with an arrow, and an open one](how-to-edit/fold-box.png)

It works like the coloured boxes: `???` in place of `!!!`, any of the same
types, and the text pushed in by 4 spaces.

---

## 7. Tabs inside a page

For the same instructions in a few versions, where the reader picks one.

**Type this:**

```markdown
=== "On the screen"

    Press **STOP** in the CONTROLS.

=== "Game controller"

    Press **B**.

=== "Control panel"

    Press the big round button.
```

**You get:** (click a tab to switch)

![Three tabs: On the screen, Game controller, Control panel](how-to-edit/tabs-in-a-page.png)

- A blank line after each `=== "Name"` line.
- The tab's text pushed in by 4 spaces, just as in a box. If it isn't, the
  tab comes out empty, with its text below the tabs.
- Keep the tabs together, with nothing between them that is not pushed in.

For tabs across the top of the website, see
[section 11](#tabs-across-the-top-instead).

---

## 8. Keys, icons, checklists and commands

**Type this:**

````markdown
Press ++ctrl+s++ to save.

:material-wrench: Fix &nbsp; :material-camera: Cameras &nbsp; :material-alert: Careful

- [x] Arm switched on
- [ ] Cameras checked

Type `zensical serve` in the terminal, or show a whole command:

```bash
cd ~/arm_manual
```
````

**You get:**

![Keyboard keys, three icons, a checklist, and commands](how-to-edit/keys-icons-checklist.png)

- **Keys:** `++ctrl+s++`, `++w++`, `++shift+tab++`.
- **Icons:** `:material-NAME:`. Find a name at
  <https://pictogrammers.com/library/mdi/> (search "robot", say, and use the
  name shown, like `:material-robot-industrial:`). Lucide icons work too:
  `:lucide-camera:`, names from <https://lucide.dev/icons/>.
- **Checklist:** `- [x]` is ticked, `- [ ]` is empty.
- **A file name or command:** one pair of backticks inside a sentence. For
  a whole command on its own line, put three backticks above and below it.
- **Write every command so it works when pasted as it is:**
    - Put the folder in the command: start it with `cd ~/arm_manual &&`
      (or `cd ~/arm_ws &&`), or give the program's whole path, as in
      `~/arm_ws/scripts/new_arm_setup.py`. A command that works only from
      one folder fails from any other with `No such file or directory`.
    - Keep it on one line, joined with `&&`, so one paste does it all.
    - Leave nothing in it for the reader to change. If it needs a name,
      have the program ask for it, or use a fixed folder name the page
      tells them to make (`~/Downloads/new-part`).
    - Before it, say to paste it into a terminal and press **Enter**, and
      link to [Terminal Commands](docs/maintain/type-a-command.md)
      (from a page in `docs/`, the link is relative, as in
      `../maintain/type-a-command.md`). After it, say what it prints when it
      worked, and how long it takes.

---

## 9. Pictures

### Add a picture

1. Copy the picture: take a screenshot, or right-click the picture file in
   your file manager and choose Copy.
2. In VS Code, click in the page where the picture should go and press
   **Ctrl+V**. (Or drag the file into the page **while holding Shift**.)
3. VS Code copies the picture into the `images/` folder beside the page and
   writes a line like this one:

   ```markdown
   ![alt text](images/the-picture.png)
   ```

4. **Replace `alt text` with what the picture shows.** Screen readers read
   it aloud, and it shows if the picture cannot load.
5. **Rename the file** so its name says what it shows: right-click it in
   the Explorer → **Rename**. Use small letters and dashes, no spaces:
   `arm-power-plug.png`. VS Code offers to fix the link in the page. Say
   yes.

To do it by hand instead: put the file in the `images/` folder next to the
page and type `![What it shows](images/the-file.png)`.

- **The name in the link must match the file exactly, capitals too.**
  `Photo.PNG` and `photo.png` are different files to the website. A wrong
  name gives a broken picture, and **no warning** in the terminal.
- **Shrink phone photos before adding them.** About 1500 pixels wide is
  plenty. Every picture goes into the repo and into the offline copy on the
  station computer.

### Make it smaller, and give it a frame

**Type this:**

```markdown
![The main window](images/ops-window.png){ .framed width="350" }
```

**You get:**

![A screenshot shrunk to 350 pixels wide, with a thin frame](how-to-edit/picture-sized.png)

- `width="350"` is the width in pixels. Without it, the picture fills the
  page's width (or its own width, if that is smaller).
- `.framed` adds a thin border. The manual's screenshots all have one, so
  dark pictures don't blend into the website's dark mode.
- Keep the `{ … }` on the same line as the picture, straight after it.

### Two pictures side by side

**Type this:**

```markdown
<div class="grid" markdown>

![The mission list](images/mission-list.png){ .framed }

![A mission's briefing](images/mission-briefing.png){ .framed }

</div>
```

**You get:**

![Two screenshots next to each other](how-to-edit/pictures-side-by-side.png)

Keep the blank lines exactly as shown. On a computer screen, two pictures
fit side by side. A third one starts a new row.

### A caption under a picture

**Type this:**

```markdown
<figure markdown="span">
  ![The Options menu](images/options-menu.png){ .framed width="300" }
  <figcaption>The Options menu</figcaption>
</figure>
```

**You get:**

![A centred picture with a caption in italics under it](how-to-edit/picture-caption.png)

### A picture beside the text

**Type this:**

```markdown
![The Options menu](images/options-menu.png){ .framed align=right width="200" }

The text after a picture with `align=right` flows down its left side,
like a picture in a newspaper. Use `align=left` to put the picture on
the left instead. This works best with a small picture and a paragraph
or two of text beside it.
```

**You get:**

![Text with a small picture on its right](how-to-edit/picture-beside-text.png)

### Circles, arrows and labels

To show a reader where something is, mark the picture before adding it: a
ring round the thing, and a short label with an arrow to it. Use the
manual's amber (`#FFB300`) with a thin black edge, as its other pictures
do, and write the words the screen shows, the way the page names them.
Any picture editor can do it.

**The station's own windows** (the main window, Exploration Descent,
Objects and tags, and TurboWarp's block editor) are made by a script
instead, so they can be made again when the screens change. On a computer
with the station built in `~/arm_ws`, paste this into a terminal:

```bash
~/arm_manual/scripts/screenshots/make_pictures.sh
```

Nothing opens on the screen. It ends with `Done.`, having written the
pictures into `docs/` over the old ones. Look at them in the preview
(section 1), then commit. What each picture rings and says is in
`scripts/screenshots/make_pictures.py`, one short block per picture.
TurboWarp's pictures need TurboWarp and one more word: the top of
`scripts/screenshots/make_pictures.sh` says how.

### A picture you don't have yet

Leave a **photo** box where it goes (section 5), saying what the picture
must show:

```markdown
!!! photo "Photo needed: the arm's smart plug, with its light on"
    Take it from the front, so the light shows.
```

Replace the box with the picture once you have it.

---

## 10. Add a new page

Say the new page is "Noisy Arm", in the **Troubleshooting** section.

1. **Make the file.** In VS Code's Explorer, right-click `docs/fix/` →
   **New File** → `arm-is-noisy.md`. Small letters and dashes, no spaces.
2. **Give it a title** on its first line, then write the page. A title is
   a short name with each main word capitalised, like **Noisy Arm** or
   **Daily Startup**: not a sentence (*The arm is noisy*), and not a word
   that says nothing on its own (*Problems*). Headings inside the page
   follow the same rule, and each says what its section holds, so a
   reader can tell it from the ones beside it: **Turning On the Game**,
   not *Offering the Game*; **Choosing the Song Between Missions**, not
   *Choosing the Song*.

   ```markdown
   # Noisy Arm

   What to do when the arm hums, clicks or grinds.
   ```

3. **Add it to the menu.** Open `zensical.toml` and find `nav`. Under
   `"Troubleshooting"`, add a line where the page should
   appear: the menu keeps this order. The pages a reader needs most go
   first, and a page goes beside the ones most like it.

   ```toml
       { "Noisy Arm" = "fix/arm-is-noisy.md" },
   ```

   The words in the first quotes are what the menu shows. The second is the
   file's path, starting inside `docs/`. Keep the comma at the end, and
   line it up with the lines around it. In a section split into groups,
   like **Running the Exhibit**, put the line inside its group: see
   [Groups inside a section](#groups-inside-a-section).
4. **Save both files** and look at the menu in the browser.

If you skip step 3, the page is still built, but nothing in the menu leads
to it, and **nothing warns you**. If the path in step 3 has a typo, the
menu shows the entry but clicking it goes nowhere, also with no warning.
So click your new entry once in the browser.

---

## 11. Add a new section to the menu

The names with an arrow in the left menu (**Running the Exhibit**,
**Troubleshooting**, **Maintenance**, **Mission Guides**…) are sections. Each is a folder in `docs/`. The
arrow opens and closes the list of the section's pages; the section
holding the page you are reading opens by itself.

The menu numbers itself, in the order of `nav` in `zensical.toml`: every
entry after Home gets a number, each entry inside a section a letter, and
each page inside a group a number again (**3** Running the Exhibit, **3a**
Startup, Missions and Shutdown, **3a1** Daily Startup). Don't type them; moving an entry in
`nav` renumbers the rest. These are not the page's own section numbers
(section 3).

To add a section, say
**Workshop**:

1. **Make a folder:** `docs/workshop/`.
2. **Make its front page,** `docs/workshop/index.md`:

   ```markdown
   # Workshop

   Looking after the arm's parts between classes.
   ```

   Clicking the section's name in the menu opens this page. Clicking its
   arrow opens the list of its pages without leaving the page you are on.
3. **Add its pages** to the folder, as in section 10.
4. **Add the section to `nav`** in `zensical.toml`, at the place it should
   appear in the menu. Here it goes between `"Software Docs"` and
   `"Project Records"`:

   ```toml
     { "Workshop" = [
         "workshop/index.md",
         { "Gripper Cleaning" = "workshop/clean-the-gripper.md" },
     ] },
   ```

   The section's name, then its pages in `[ … ]`: the front page first, on
   its own line, then one line per page. The `] },` closes the section.

**You get:**

![The menu, with the new Workshop section and its page ringed](how-to-edit/new-section-in-menu.png)

**A section that is only one page,** like Software Docs today, is one line,
with no arrow:

```toml
  { "Software Docs" = "software/index.md" },
```

**Add it to the Home page too,** if it should have a card there. Copy one of
the cards in `docs/index.md` and change it:

```markdown
-   :material-hammer-wrench: **[Workshop](workshop/index.md)**

    ---

    Looking after the arm's parts between classes.
```

### Groups inside a section

A section with many pages is split into groups, so that its list stays
short: **Running the Exhibit** has five (Startup, Missions and Shutdown;
Screens and Controls; and three more), and **Mission Guides** has three.
A group has an arrow like a section, but no page or folder of its own: its
pages stay in the section's folder. In `nav`, a group is a name and its
pages in `[ … ]`, inside the section:

```toml
  { "Running the Exhibit" = [
      "operate/index.md",
      { "Startup, Missions and Shutdown" = [
          { "Daily Startup" = "operate/start-the-day.md" },
          { "Running Missions" = "operate/run-a-mission.md" },
          { "Daily Shutdown" = "operate/end-the-day.md" },
      ] },
      # ... then the section's other groups, the same way
  ] },
```

The section's front page (`operate/index.md`) lists the same groups, with
the same names and its pages in the same order: change both together.

**Name a group by what is in it.** Someone who has never seen the exhibit
should be able to guess its pages from the name alone: **Sound, Lighting
and Mission Editing**, **Block Coding and Landing Game**. Not by how often it is
needed (*Occasional Tasks*), and not with a word that could hold anything
(*Extra Activities*, *Other*, *More*). If no short name covers every page in
a group, the pages belong in different groups, or beside other pages they
are more like.

### Tabs across the top instead

To show the sections as tabs across the top of the website, add one line
to the `features` list in `zensical.toml`:

```toml
  "navigation.tabs",
```

**You get:** (with this many sections, the row of tabs runs past the
right edge, and the example Workshop with it)

![The sections as tabs along the top, with the open tab's pages in the left menu](how-to-edit/tabs-across-the-top.png)

The left menu then lists only the pages of the tab that's open. Delete the
line to go back.

---

## 12. Put your changes on the website

Two copies need updating: the **website** on GitHub, and the **offline copy**
on the station computer.

**The website:**

1. Check every page you changed in the browser.
2. Commit. In VS Code's **Source Control** panel (**Ctrl+Shift+G**), check
   the list of changed files, type a message that says what changed
   ("Fix: a page for when the arm is noisy"), and press **Commit**. Then
   press **Sync Changes** (or **Push**). If it asks you to sign in to
   GitHub, sign in with the account that is in the `orbital-reach`
   organization.

   **The first time on a computer**, git needs a name and email to put on
   your changes, and refuses to commit without them. On Ubuntu, paste
   this into a terminal, but before pressing **Enter**, change `Your Name` and `you@example.com` to
   your own (use the arrow keys to move back along the line), keeping the
   quote marks:

   ```bash
   git config --global user.name "Your Name" && git config --global user.email "you@example.com"
   ```

   Or, instead of VS Code's buttons, in a terminal on Ubuntu (change the
   message between the quote marks to say what you changed):

   ```bash
   cd ~/arm_manual && git add docs zensical.toml && git commit -m "Fix: a page for when the arm is noisy" && git push
   ```

   The first time, `git push` needs this computer signed in to GitHub:
   the README's
   [Set it up on your computer, once](README.md#set-it-up-on-your-computer-once-ubuntu)
   says how.

3. GitHub rebuilds the website by itself. The repo's **Actions** tab shows
   the build. When it turns green, the change is on
   <https://orbital-reach.github.io/manual/>. If it turns red, click it to
   read why. The same build remakes the zip that teachers download to read
   without internet, and the PDF that the **Open the PDF** button opens
   (`scripts/make_pdf.py`): every page in `nav`, in its order. A page not
   in `nav` is not in the PDF. Both are on the Offline Copy page
   (`docs/read-offline.md`).

**The station computer's copy** (it needs internet for the `git pull`):

```bash
cd ~/arm_manual && git pull && scripts/install-offline.sh --build
```

It fetches the PDF from the website, so run it once the website's build
has turned green.

**The PDF on your own computer**, to see how a change prints before you
push it. Once, with internet (it installs a browser for the script to
print with, which takes about 280 MB):

```bash
cd ~/arm_manual && env -u PYTHONPATH .venv/bin/pip install playwright==1.65.3 pypdf==7.3.0 && env -u PYTHONPATH .venv/bin/python -m playwright install --only-shell chromium
```

Then each time:

```bash
cd ~/arm_manual && env -u PYTHONPATH .venv/bin/zensical build --clean && env -u PYTHONPATH .venv/bin/python scripts/make_pdf.py
```

It takes about a minute, and ends with a line like `wrote
/home/you/arm_manual/site/orbital-reach-manual.pdf: 256 pages, 13.0 MB, 0
warnings`. Open that file. A line starting `WARNING:` says what did not
come out right, such as a picture that did not load or a link to a heading
that is not there.

**Small text fix from any browser:** the **pencil** button at the top right
of a page opens it in GitHub's editor. Committing there rebuilds the website
in the same way. To see the change on the station computer, run the command
above.

---

## 13. When something looks wrong

Most mistakes give **no warning**. The page just looks wrong. Find what you
see:

| You see | Why | Fix |
|---|---|---|
| An empty box, with its text under it | The text is not pushed in by 4 spaces | Push each line of the box's text in by 4 spaces |
| A tab with nothing in it, and its text under the tabs | The same: not pushed in | 4 spaces, and a blank line after the `===` line |
| A line of text full of `\|` where a table should be | No blank line above the table | Add a blank line above it |
| Two lines joined into one | A single Enter between them | Leave a blank line between them, or make them a list |
| A broken-picture icon, or just the picture's description | The path or the capitals in the link don't match the file | Compare the link with the file's name in `images/` |
| The page is missing from the menu | It is not in `nav` | Section 10, step 3 |
| A menu entry that goes nowhere | A typo in its path in `nav` | Compare it with the file's path inside `docs/` |
| `page does not exist` in the terminal, with a file name and line | A link to a page that isn't there | Fix the link on that line |
| `No such file or directory` when you start it | The build program is not installed here yet | Section 1, "No such file or directory?" |
| `Error: Address already in use (os error 98)` | Something else is using the address | Section 1: the command with `localhost:8001` |
| The website hasn't changed | Not pushed, or the build failed | Push. Look at the Actions tab on GitHub |
| The build is red at `python scripts/make_pdf.py` | The PDF could not be made, so the website was not updated | Click the step to read why. If a download failed, press **Run workflow** on the Actions tab to try again |
| A `WARNING:` line in the build's PDF step | Something in the PDF did not come out right; the line says what | Fix it on the page the line names |
| A page is missing from the PDF | It is not in `nav` | Section 10, step 3 |
| **Open the PDF** opens nothing in your own preview | Only GitHub's build makes the PDF | Ignore it, or make one: section 12, "The PDF on your own computer" |

For anything not covered here, Zensical's own documentation is at
<https://zensical.org/docs/>.
