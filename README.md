# Orbital Reach Robot Arm: manual

The teachers' manual, as a website. Pages are Markdown files in `docs/`;
`zensical.toml` puts them together.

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

## Publish it

The website is <https://orbital-reach.github.io/manual/>. Push to `main`
and GitHub rebuilds it by itself (`.github/workflows/docs.yml`); the repo's
Actions tab shows each build.

## Add a page

1. Make a `.md` file in the right section folder, e.g. `docs/fix/no-camera.md`.
2. Add it to `nav` in `zensical.toml`, under its section.
3. Paste or drag photos straight into the page in VS Code: it copies them
   in and writes the link.

## Boxes you can use

```markdown
!!! warning "Title"        yellow: be careful
!!! danger "Title"         red: can hurt someone or break something
!!! tip "Title"            green: a helpful hint
!!! photo "Photo needed"   a picture still has to go here
!!! check "To check"       something a person must confirm
```

The box's text goes on the lines under it, indented by 4 spaces.
