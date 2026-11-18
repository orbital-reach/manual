# Add a part's files

The files for 3D parts, posters and decorations are kept on GitHub, on one
download page called
[Parts files](https://github.com/orbital-reach/manual/releases/tag/parts).
You can add to it from any web browser, with no software to install.

The download page also lists two **Source code** files. GitHub adds those
by itself; they hold this manual's own text, not any parts.

**You need:** a free GitHub account, added to the **orbital-reach**
organization. Ask one of its owners to add you.

!!! check "To check: draft, not yet followed by anyone"
    - [x] Create the Parts files download page (tag `parts`), so the links
          on this page work
    - [ ] Follow the steps once, start to finish, and fix anything that
          differs
    - [ ] Add screenshots of the GitHub pages

## 1. Get the files ready

1. From SolidWorks, export the part as **STL** (for printing) and **STEP**
   (for other CAD programs), and save its drawing as a **PDF**.
2. Put those, and the SolidWorks files themselves, into one **zip** file
   named after the part. Use small letters and dashes, no spaces:
   `lunar-lander.zip`, not `Lunar Lander.zip`.

For a poster, zip the print-ready PDF together with the file it was made in.

## 2. Add them to the download page

1. Open [Parts files](https://github.com/orbital-reach/manual/releases/tag/parts)
   and sign in to GitHub.
2. Press **Edit** (the pencil).
3. Drag the zip onto the box that says **Attach binaries by dropping them
   here or selecting them**, and wait for it to finish uploading.
4. Press **Update release**.

The file is now on the download page, at an address that never changes:

```
https://github.com/orbital-reach/manual/releases/download/parts/lunar-lander.zip
```

**To replace a file** with a newer version: press **Edit**, delete the old
file, add the new one **with the same name**, and press **Update release**.
Links to it keep working.

## 3. Put it in the manual (optional)

The file is already downloadable. To also list it in this manual:

1. Open the [Reproduce](index.md) page and press the **pencil** at its top
   right. This opens the page in GitHub's editor.
2. Add a line to the table, copying the lines already there. A download
   link looks like this:

    ```markdown
    [Download (ZIP)](https://github.com/orbital-reach/manual/releases/download/parts/lunar-lander.zip)
    ```

3. Press the **Preview** tab to check it, then **Commit changes**.

The website updates by itself once GitHub has rebuilt it: the
[Actions](https://github.com/orbital-reach/manual/actions) page shows a
green tick when it is done.

!!! note "The copy on the station computer does not update by itself"
    It stays as it was until someone refreshes it, which needs internet or
    a USB stick. The online manual is always the newest.
