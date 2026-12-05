# Add a part's files

Every part has a folder in this manual, in `docs/reproduce/parts/`, that
holds its files and a page about it. The website serves the files from
there, so teachers download them straight from the part's page on the
[Parts](parts/index.md) list. The offline copy on the station computer has
them too.

There are three ways to add a part, depending on who you are.

## From the team's computer

**You need:** a computer running Ubuntu, with the manual's folder,
`~/arm_manual`, that can send changes to GitHub: the manual's
[README](https://github.com/orbital-reach/manual#set-it-up-on-your-computer-once-ubuntu)
says how to set one up. Each command below is pasted into a terminal
(**Ctrl+Alt+T**) with **Ctrl+Shift+V**, then **Enter**:
[Type a command in the terminal](../fix/type-a-command.md).

1. From SolidWorks, export the part as **STL** (for printing) and **STEP**
   (for other CAD programs), and save its drawing as a **PDF**.
2. Make a folder called **new-part** in your **Downloads** folder (in the
   file manager: open **Downloads**, right-click an empty space, **New
   Folder**). Put the files from step 1 in it, with the SolidWorks files,
   and a photo of a printed one if you have it. Use an empty **new-part**
   folder for each part: if one is already there from a part before,
   delete it first.
3. Add them to the manual:

    ```bash
    cd ~/arm_manual && scripts/parts.py add ~/Downloads/new-part/
    ```

    It asks for the **Part name**. Type the part's name as its page should show
    it, for example `Moon rock (small)`, and press **Enter**.

    This makes the part's folder and its page, copies the files in, and
    adds the part to the [Parts](parts/index.md) list. To add more files
    later, or newer versions of the same files, do steps 2 and 3 again and
    type the same name.

4. Fill in the page it made. Its last lines say where: for
   `Moon rock (small)`, `docs/reproduce/parts/moon-rock-small/index.md`.
   Say what the part is, where it goes, which tool picks it up, and how to
   print it. Its **To fill in** boxes say what is still missing.
5. Look at it:

    ```bash
    cd ~/arm_manual && env -u PYTHONPATH .venv/bin/zensical serve
    ```

    Then open <http://localhost:8000/reproduce/parts/> in a browser. When
    you have finished looking, click in the terminal and press **Ctrl+C**
    to stop it.

6. Put it on the website:

    ```bash
    cd ~/arm_manual && scripts/parts.py publish
    ```

    It checks the pages, shows what will go, and asks before it sends
    anything: type **y** and press **Enter**. It sends only the parts:
    other changes to the manual stay on this computer until you publish
    them the usual way.

The script also prints the commands for steps 5 and 6 when it finishes
step 3, ready to paste.

!!! warning "Keep each file under 50 MB"
    The script refuses bigger ones. Every version of every file also stays
    in the manual's history for good, so replace a big file only when the
    part really changed.

!!! tip "SolidWorks file names"
    The script keeps each file's name as it is, because a SolidWorks
    assembly finds its parts by their file names.

## STEP and SolidWorks files for parts already here

!!! check "Still to come"
    - [ ] The STEP and SolidWorks files of the parts here. The team's
          OneDrive folders for them, `.STEP files` and `.SLDPRT files`,
          downloaded empty on 2026-12-01; asked for again.

They go in the same folder as the part's STL. When a download holds
files for many parts, let the script sort them, from the team's
computer:

1. Unzip the download into your **Downloads** folder (right-click it,
   **Extract**), and rename the folder it makes to **cad-files**
   (right-click it, **Rename**).
2. See where each file would go. This copies nothing:

    ```bash
    cd ~/arm_manual && scripts/parts.py sort --dry-run ~/Downloads/cad-files/
    ```

3. If that looks right, copy them in:

    ```bash
    cd ~/arm_manual && scripts/parts.py sort ~/Downloads/cad-files/
    ```

    It copies each file into the folder of the part that has a file of the
    same name: `half digger 3.0.SLDPRT` goes beside `half digger 3.0.STL`.
    It looks inside folders within folders too, and adds each file to its
    part's download table.

4. A file whose name matches no part is listed as **not placed**, with a
   line under the list to paste for each one. When it asks for the
   **Part name**, type the part's name as its page shows it.
5. Look at the pages and publish them, with the commands it prints last
   (the same as steps 5 and 6 above).

## From a web browser, with a GitHub account

Anyone with a free GitHub account can offer a part. GitHub turns it into a
request, and someone on the team checks it before it goes on the website.

!!! check "To check: not yet followed by anyone"
    - [ ] Follow these steps once, start to finish, and fix anything that
          differs
    - [ ] Add screenshots of the GitHub pages

1. Name a folder on your computer after the part, in small letters and
   dashes (`lunar-lander`, not `Lunar Lander`), and put the part's files
   in it.
2. Open the
   [parts folder on GitHub](https://github.com/orbital-reach/manual/tree/main/docs/reproduce/parts)
   and sign in.
3. Press **Add file**, then **Upload files**, and drag your folder onto the
   page. GitHub takes files of up to 25 MB this way.
4. Press **Propose changes**, then **Create pull request**.

**For the team:** check the files, and merge the request on GitHub. Then,
on the team's computer, paste this into a terminal and press **Enter**. It
writes the new part's page and adds it to the list:

```bash
cd ~/arm_manual && git pull && scripts/parts.py publish
```

Fill in its page, and publish again with the same command.

## Without a GitHub account

Send the files to the team, and say what the part is and how you use it.
We will add it.

!!! check "To check"
    - [ ] Who teachers send part files to, and how
