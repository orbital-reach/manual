# Orbital Reach Robot Arm: manual

The teachers' manual, as a website. Pages are Markdown files in `docs/`;
`zensical.toml` puts them together.

**To edit it:** [HOW-TO-EDIT.md](HOW-TO-EDIT.md) shows what to type for
text, pictures, boxes, tabs, new pages and new sections, with a picture of
each result.

## See it while you write

```bash
.venv/bin/zensical serve
```

Then open <http://localhost:8000>. The page reloads each time you save a
file. Stop it with Ctrl+C.

## Make the offline copy

```bash
.venv/bin/zensical build --clean
```

That writes `site/`, a folder that opens with no internet: double-click
`site/index.html`. This is the copy for the station computer.

## Put it on the station computer

The trailer has no internet, so the station computer keeps its own copy,
opened from a **Manual** icon on its desktop. Once, while that computer has
internet:

```bash
git clone https://github.com/orbital-reach/manual.git ~/arm_manual
~/arm_manual/scripts/install-offline.sh
```

That builds the copy and installs the icon. To bring the copy up to date
later (needs internet for the pull):

```bash
cd ~/arm_manual && git pull && scripts/install-offline.sh --build
```

Keep the folder out of hidden folders (names starting with a dot): Firefox
cannot open pages there, and the script refuses.

## Publish it

The website is <https://orbital-reach.github.io/manual/>. Push to `main`
and GitHub rebuilds it by itself (`.github/workflows/docs.yml`); the repo's
Actions tab shows each build.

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
