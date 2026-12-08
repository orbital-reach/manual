#!/usr/bin/env python3
"""Part files for the manual: add them, write their pages, and publish them.

Each part is a folder in docs/reproduce/parts/ that holds its files (STL,
STEP, SolidWorks, drawings) and a page, index.md, saying what the part is
and how to use it. The website serves the files from there, so a teacher
downloads them from the part's page, and the station computer's offline
copy of the manual has them too.

    scripts/parts.py add ~/Downloads/new-part/    # asks for the part's name
    scripts/parts.py add --name "Moon rock (small)" ~/Downloads/new-part/
    scripts/parts.py sort ~/Downloads/cad-files/
    scripts/parts.py refresh      # rewrite the download tables and the list
    scripts/parts.py publish      # check, commit the parts, and push

add      copies files into the part's folder, making the folder and its page
         the first time, then runs refresh. Without --name it asks for the
         name, so the manual's command can be pasted as it is, unedited.
         Run it again with the same name to add files, or newer versions of
         the same files. It commits nothing.

sort     files a whole download among the parts already here: each file goes
         into the part folder holding a file of the same name (its STL, say),
         so "half digger 3.0.SLDPRT" joins "half digger 3.0.STL". It looks
         in folders inside folders too. Files it cannot place are listed,
         each part file with an `add` command to paste. Then it runs
         refresh. It commits nothing.

Every command this script tells the person to run next is printed whole,
starting with a `cd` to this folder, so it can be pasted into any terminal.
         --dry-run says where each file would go and copies nothing.

refresh  rewrites, from what is in the folders, each part page's download
         table (between its <!-- parts:files --> lines) and the list on
         docs/reproduce/parts/index.md (between its <!-- parts:list -->
         lines). A part folder with no index.md, such as one added on
         GitHub's website, gets one. It also checks every link on those
         pages, which the build does not: Zensical 0.1.2 builds a page that
         links to a missing file and says "No issues found" (tried
         2026-12-01).

publish  runs refresh, builds the site to check it, and asks. Then it
         commits ONLY docs/reproduce/parts/ (other changes to the manual,
         staged or not, stay here uncommitted; a pull, when one is needed,
         leaves them unstaged), pulls if GitHub has newer commits, and
         pushes to main.
         GitHub then rebuilds the website by itself.
"""

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tomllib
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS_REL = 'docs/reproduce/parts'
PARTS = ROOT / PARTS_REL
BRANCH = 'main'

# What each kind of file is for, in the order a part's download table lists
# them: the one most teachers want first. Anything else is refused by `add`.
KINDS = {
    '.stl': '3D print it (in any slicer: Cura, PrusaSlicer, Bambu Studio)',
    '.3mf': '3D print it, with its print settings',
    '.obj': '3D print it, or look at it',
    '.step': 'change it, in any CAD program (Onshape, Fusion, FreeCAD)',
    '.stp': 'change it, in any CAD program (Onshape, Fusion, FreeCAD)',
    '.pdf': 'see its sizes, or make it by hand',
    '.dxf': 'cut it, on a laser cutter',
    '.svg': 'cut it, on a laser cutter',
    '.sldprt': 'edit the original part, in SolidWorks',
    '.sldasm': 'edit the original assembly, in SolidWorks (download its parts too)',
    '.slddrw': 'edit the original drawing, in SolidWorks',
    '.f3d': 'edit the original, in Fusion',
    '.fcstd': 'edit the original, in FreeCAD',
    '.zip': 'get several files in one download',
}
# Photos may sit in a part's folder, for its page; they are not listed as
# downloads.
PICTURES = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}
KNOWN = set(KINDS) | PICTURES
# Left behind by other programs, never copied: SolidWorks' lock files start
# with ~$, and Windows and macOS leave these.
JUNK = {'thumbs.db', 'desktop.ini', '.ds_store'}

# GitHub refuses a file over 100 MB and warns over 50 MB, and its website
# takes at most 25 MB per file. Every version of a file also stays in the
# manual's history for good, so each big file makes every later copy of the
# manual bigger.
MAX_MB = 50
WARN_MB = 25

FILES_START = ('<!-- parts:files: scripts/parts.py writes this table from the '
               'files in this folder. Anything between these two lines is '
               'replaced. -->')
FILES_END = '<!-- /parts:files -->'
LIST_START = ('<!-- parts:list: scripts/parts.py writes this list from the '
              'folders here. Anything between these two lines is replaced. -->')
LIST_END = '<!-- /parts:list -->'

PAGE = '''---
# title: the part's name, at the top of its page and in the Parts list.
# description: one line about it, for the Parts list.
title: {title}
description: {description}
---

# {heading}

{about}

## Download

{files_start}
{files_end}

## Placement and Use

!!! check "To fill in"
    - [ ] Where it goes in the enclosure: on the floor, hanging from the
          ceiling rack, or on a wall
    - [ ] Which tool picks it up: flexible gripper, adaptive gripper, or
          magnet
    - [ ] Which missions use it

## Printing

!!! check "To fill in"
    - [ ] Material and colour
    - [ ] Layer height, infill, and whether it needs supports
    - [ ] Its size and weight, measured on a printed one
    - [ ] Anything added after printing: a magnet, a steel washer, a tag
'''

ABOUT_TO_FILL = '''!!! check "To fill in"
    - [ ] What it is, in a sentence or two, with a photo of a printed one.
          Put the same sentence in `description` at the top of this file,
          for the Parts list.'''


class Stop(Exception):
    """A reason to stop, said to the person in plain words."""


def slugify(name):
    slug = re.sub(r'[^a-z0-9]+', '-', name.casefold()).strip('-')
    if not slug:
        raise Stop(f'"{name}" has no letters or digits to name a folder with.')
    return slug


def is_junk(path):
    return (path.name.startswith(('~$', '.'))
            or path.name.casefold() in JUNK)


def front_matter(page):
    """The `key: value` lines between a page's two `---` lines, as a dict."""
    lines = page.read_text(encoding='utf-8').splitlines()
    if not lines or lines[0].strip() != '---':
        return {}
    found = {}
    for line in lines[1:]:
        if line.strip() == '---':
            break
        if not line.strip() or line.lstrip().startswith('#') or ':' not in line:
            continue
        key, value = line.split(':', 1)
        value = value.strip()
        if value.startswith('"'):
            try:
                value = json.loads(value)
            except ValueError:
                value = value.strip('"')
        else:
            value = value.strip("'")
        found[key.strip()] = value
    return found


def yaml_string(text):
    # A double-quoted YAML string is a JSON string, so json.dumps quotes it
    # safely whatever it holds (colons, quotes, #).
    return json.dumps(text, ensure_ascii=False)


def size_text(n):
    if n >= 1024 * 1024:
        return f'{n / (1024 * 1024):.1f} MB'
    return f'{max(1, round(n / 1024))} KB'


def link_target(name):
    return urllib.parse.quote(name)


def write(path, text):
    """Write by rename, so a reader never meets the file half written."""
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(text, encoding='utf-8')
    if path.exists():
        os.chmod(tmp, path.stat().st_mode)
    os.replace(tmp, path)


def replace_between(text, start, end, body, where):
    if text.count(start) != 1 or text.count(end) != 1:
        raise Stop(f'{where}: the two lines\n    {start}\n    {end}\n'
                   f'must each be there once, and they are not. Put them '
                   f'back (copy them from another part\'s page), then run '
                   f'this again.')
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    return f'{head}{start}\n{body}\n{end}{tail}'


def part_files(folder):
    """The files a part's page offers to download, in table order."""
    order = list(KINDS)
    files = [p for p in folder.iterdir()
             if p.is_file() and p.name != 'index.md' and not is_junk(p)
             and p.suffix.casefold() not in PICTURES]
    return sorted(files, key=lambda p: (
        order.index(p.suffix.casefold()) if p.suffix.casefold() in KINDS else len(order),
        p.name.casefold()))


def files_table(folder):
    files = part_files(folder)
    if not files:
        return 'No files yet.'
    rows = ['| File | Use it to | Size |', '|---|---|---|']
    for p in files:
        use = KINDS.get(p.suffix.casefold(), '')
        rows.append(f'| [`{p.name}`]({link_target(p.name)}) | {use} '
                    f'| {size_text(p.stat().st_size)} |')
    return '\n'.join(rows)


def part_folders():
    if not PARTS.is_dir():
        return []
    return sorted((p for p in PARTS.iterdir() if p.is_dir() and not is_junk(p)),
                  key=lambda p: p.name)


def title_of(folder):
    page = folder / 'index.md'
    if page.exists():
        title = front_matter(page).get('title')
        if title:
            return title
    return folder.name.replace('-', ' ').capitalize()


def new_page(title, description='', photo=''):
    about = description or ABOUT_TO_FILL
    if photo:
        about = f'![{title}]({link_target(photo)}){{ width="400" }}\n\n{about}'
    return PAGE.format(
        title=yaml_string(title), description=yaml_string(description),
        heading=title, about=about,
        files_start=FILES_START, files_end=FILES_END)


def list_table(folders):
    if not folders:
        return 'No parts yet.'
    rows = ['| Part | What it is | Files |', '|---|---|---|']
    for folder in sorted(folders, key=lambda f: title_of(f).casefold()):
        meta = front_matter(folder / 'index.md')
        kinds = []
        for p in part_files(folder):
            kind = p.suffix.lstrip('.').upper()
            if kind not in kinds:
                kinds.append(kind)
        # One line in a table: a line break would end the row.
        description = ' '.join(meta.get('description', '').split()).replace('|', '\\|')
        rows.append(f'| [{title_of(folder)}]({link_target(folder.name)}/index.md) '
                    f'| {description} | {", ".join(kinds)} |')
    return '\n'.join(rows)


LINK = re.compile(r'\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)')


def broken_links(page):
    """Links on `page` to files that are not there."""
    broken = []
    for target in LINK.findall(page.read_text(encoding='utf-8')):
        if '://' in target or target.startswith(('#', 'mailto:')):
            continue
        path = urllib.parse.unquote(target.split('#', 1)[0])
        if path and not (page.parent / path).exists():
            broken.append(target)
    return broken


def refresh(quiet=False):
    """Rewrite the generated tables, and return what is wrong, as lines."""
    index = PARTS / 'index.md'
    if not index.exists():
        raise Stop(f'{index.relative_to(ROOT)} is missing.')
    problems, made = [], []
    folders = part_folders()
    for folder in folders:
        page = folder / 'index.md'
        if not page.exists():
            write(page, new_page(title_of(folder)))
            made.append(page)
        where = page.relative_to(ROOT)
        text = page.read_text(encoding='utf-8')
        new = replace_between(text, FILES_START, FILES_END, files_table(folder), where)
        if new != text:
            write(page, new)
        for p in folder.iterdir():
            if (p.is_file() and not is_junk(p) and p.name != 'index.md'
                    and p.suffix.casefold() not in KNOWN):
                problems.append(f'{p.relative_to(ROOT)}: not a kind of file '
                                f'this list knows; it is offered for '
                                f'download with no explanation.')
    for p in PARTS.iterdir():
        if p.is_file() and p.name != 'index.md' and not is_junk(p):
            problems.append(f'{p.relative_to(ROOT)}: a file outside any '
                            f'part\'s folder. Move it into a folder named '
                            f'after its part.')
    text = index.read_text(encoding='utf-8')
    new = replace_between(text, LIST_START, LIST_END, list_table(folders),
                          index.relative_to(ROOT))
    if new != text:
        write(index, new)
    for page in [index] + [f / 'index.md' for f in folders]:
        for target in broken_links(page):
            problems.append(f'{page.relative_to(ROOT)}: links to "{target}", '
                            f'which is not there.')
    if not quiet:
        for page in made:
            print(f'made {page.relative_to(ROOT)} (fill it in)')
    return problems


def gather(sources):
    """The files to add: each file named, and the files directly in each folder."""
    files, skipped = [], []
    for source in sources:
        source = Path(source).expanduser()
        if source.is_dir():
            for p in sorted(source.iterdir()):
                if p.is_dir():
                    skipped.append(f'{p}: a folder inside a folder; give '
                                   f'its files separately')
                elif is_junk(p):
                    pass
                else:
                    files.append(p)
        elif source.is_file():
            files.append(source)
        else:
            raise Stop(f'{source}: no such file or folder.')
    return files, skipped


def here(command):
    """`command` as one line to paste anywhere: it goes to this folder first."""
    return f'cd {shlex.quote(str(ROOT))} && {command}'


def next_steps(page=None):
    """What to do after add or sort, each command whole, to paste."""
    steps = []
    if page is not None:
        steps.append(f'Fill in {page.relative_to(ROOT)}: what it is, how to '
                     f'use it, how to print it.')
    steps.append('Look at it. Paste this and press Enter, then open '
                 'http://localhost:8000/reproduce/parts/ in a browser\n'
                 '     (press Ctrl+C in the terminal to stop it):\n'
                 f'       {here("env -u PYTHONPATH .venv/bin/zensical serve")}')
    steps.append('Put it on the website. Paste this and press Enter:\n'
                 f'       {here("scripts/parts.py publish")}')
    return '\nNext:\n' + '\n'.join(f'  {n}. {s}' for n, s in enumerate(steps, 1))


def ask_name():
    """The part's name, typed by the person, for `add` without --name."""
    print('What is this part called? Type its name as its page should show '
          'it,\nfor example   Moon rock (small)   then press Enter.')
    try:
        name = input('Part name: ').strip()
    except EOFError:
        name = ''
    if not name:
        raise Stop('No name was typed, so nothing was added.')
    return name


def cmd_add(args):
    files, skipped = gather(args.files)
    problems = []
    for p in files:
        ext = p.suffix.casefold()
        if ext not in KNOWN:
            problems.append(f'{p.name}: not a part file. These are: '
                            f'{", ".join(sorted(KNOWN))}')
        if re.search(r'[|`\n]', p.name):
            problems.append(f'{p.name}: rename it without | or ` in its name')
        mb = p.stat().st_size / (1024 * 1024)
        if mb > MAX_MB:
            problems.append(f'{p.name}: {mb:.0f} MB, over the {MAX_MB} MB '
                            f'limit. Export it smaller, or leave it out.')
    names = [p.name.casefold() for p in files]
    for name in sorted({n for n in names if names.count(n) > 1}):
        problems.append(f'{name}: given twice')
    if problems:
        raise Stop('Nothing was added:\n  ' + '\n  '.join(problems))
    if not files:
        raise Stop('No files to add.')

    # Asked only now, once the files are known to be fine.
    title = (args.name or ask_name()).strip()
    folder = PARTS / slugify(title)
    page = folder / 'index.md'
    if page.exists():
        old = title_of(folder)
        print(f'adding to the existing part "{old}" ({folder.relative_to(ROOT)})')
    folder.mkdir(parents=True, exist_ok=True)
    for p in files:
        target = folder / p.name
        word = 'replaced' if target.exists() else 'added'
        shutil.copy2(p, target)
        mb = p.stat().st_size / (1024 * 1024)
        note = f'  ({mb:.0f} MB: big; every version stays in the history)' if mb > WARN_MB else ''
        print(f'{word} {target.relative_to(ROOT)}{note}')
    for line in skipped:
        print(f'skipped {line}')
    if not page.exists():
        pictures = [p.name for p in files if p.suffix.casefold() in PICTURES]
        write(page, new_page(title, ' '.join((args.about or '').split()),
                             pictures[0] if pictures else ''))
        print(f'made {page.relative_to(ROOT)}')
    problems = refresh(quiet=True)
    for line in problems:
        print(f'check: {line}')
    print(next_steps(page))


def cmd_sort(args):
    """File each file under the given folders into the part with its name."""
    homes = {}
    for folder in part_folders():
        for p in part_files(folder):
            homes.setdefault(p.stem.casefold(), set()).add(folder)
    files = []
    for source in args.files:
        source = Path(source).expanduser()
        if source.is_dir():
            # Only each file's own name is checked for junk: the team's
            # OneDrive folders are named ".SLDPRT files" and ".STEP files".
            files += sorted(p for p in source.rglob('*')
                            if p.is_file() and not is_junk(p))
        elif source.is_file():
            files.append(source)
        else:
            raise Stop(f'{source}: no such file or folder.')
    if not files:
        raise Stop('No files to sort.')
    placed, same, unplaced = [], [], []
    loose = []      # not placed, but `add` would take them
    for p in files:
        folders = homes.get(p.stem.casefold(), set())
        if p.suffix.casefold() in PICTURES:
            unplaced.append(f'{p}: a picture; add it if a page should show it')
            loose.append(p)
        elif p.suffix.casefold() not in KINDS:
            unplaced.append(f'{p}: not a part file')
        elif len(folders) != 1:
            why = ('no part has a file named ' + repr(p.stem) if not folders
                   else 'parts ' + ', '.join(sorted(f.name for f in folders))
                   + ' all have a file of that name')
            unplaced.append(f'{p}: {why}')
            if p.stat().st_size / (1024 * 1024) <= MAX_MB:
                loose.append(p)
        elif p.stat().st_size / (1024 * 1024) > MAX_MB:
            unplaced.append(f'{p}: over the {MAX_MB} MB limit')
        else:
            target = next(iter(folders)) / p.name
            if target.exists() and target.read_bytes() == p.read_bytes():
                same.append(target)
            else:
                placed.append((p, target))
    for p, target in placed:
        word, done = ('replace', 'replaced') if target.exists() else ('add', 'added')
        if args.dry_run:
            print(f'would {word} {target.relative_to(ROOT)}')
        else:
            shutil.copy2(p, target)
            print(f'{done} {target.relative_to(ROOT)}')
    if same:
        print(f'{len(same)} already there, the same')
    for line in unplaced:
        print(f'not placed: {line}')
    if loose:
        print('\nTo add one of these to a part, paste its line and press '
              'Enter. It asks which part:')
        for p in loose:
            print(f'  {here("scripts/parts.py add " + shlex.quote(str(p)))}')
    if args.dry_run:
        print('\n--dry-run: nothing was copied.')
        return 0
    for line in refresh(quiet=True):
        print(f'check: {line}')
    if placed:
        print(next_steps())
    return 0


def cmd_refresh(args):
    problems = refresh()
    for line in problems:
        print(f'check: {line}')
    if problems:
        return 1
    print('the part pages and the Parts list are up to date')
    return 0


def git(*args, check=True, capture=True):
    result = subprocess.run(['git', '-C', str(ROOT), *args], text=True,
                            capture_output=capture)
    if check and result.returncode != 0:
        raise Stop(f'git {" ".join(args)} failed:\n{result.stderr or result.stdout}')
    return result


def site_urls():
    with open(ROOT / 'zensical.toml', 'rb') as f:
        project = tomllib.load(f)['project']
    return project['site_url'].rstrip('/'), project['repo_url'].rstrip('/')


def cmd_publish(args):
    problems = refresh()
    if problems:
        raise Stop('Not published. Fix these first:\n  ' + '\n  '.join(problems))

    branch = git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip()
    if branch != BRANCH:
        raise Stop(f'This folder is on "{branch}", and the website is built '
                   f'from "{BRANCH}". Switch to it first: git switch {BRANCH}')
    for state in ('rebase-merge', 'rebase-apply', 'MERGE_HEAD'):
        if Path(git('rev-parse', '--git-path', state).stdout.strip()).exists():
            raise Stop('Git is in the middle of a merge or rebase here. '
                       'Finish it, or undo it, first.')

    changes = git('status', '--porcelain', '--untracked-files=all', '--',
                  PARTS_REL).stdout.splitlines()
    git('fetch', '--quiet', 'origin', BRANCH, check=False)
    unpushed = git('log', '--oneline', f'origin/{BRANCH}..HEAD',
                   check=False).stdout.splitlines()
    if not changes and not unpushed:
        print('Nothing to publish: the parts here are the same as on the website.')
        return 0

    zensical = ROOT / '.venv' / 'bin' / 'zensical'
    if not zensical.exists():
        raise Stop('The build tool is not installed here. Paste this and '
                   'press Enter (it needs internet, once):\n'
                   f'  {here("scripts/install-offline.sh --build")}\n'
                   'then run this again.')
    print('building the site, to check it...')
    env = {k: v for k, v in os.environ.items() if k != 'PYTHONPATH'}
    build = subprocess.run([str(zensical), 'build', '--clean', '--strict'],
                           cwd=ROOT, env=env, text=True, capture_output=True)
    if build.returncode != 0:
        tail = '\n'.join((build.stdout + build.stderr).splitlines()[-15:])
        raise Stop(f'Not published: the site did not build.\n{tail}')

    if changes:
        print('\nThese changes to the parts will go on the website:')
        for line in changes:
            print(f'  {line}')
    if unpushed:
        print('\nThese commits, already made here, will go too:')
        for line in unpushed:
            print(f'  {line}')
    if not args.yes:
        answer = input('\nPublish them? Type y and press Enter: ').strip().casefold()
        if answer not in ('y', 'yes'):
            print('Not published. Nothing was committed or sent.')
            return 1

    if changes:
        git('add', '--all', '--', PARTS_REL)
        touched = sorted({line[3:].split(PARTS_REL + '/', 1)[-1].split('/', 1)[0]
                          for line in changes})
        names = [title_of(PARTS / t) for t in touched
                 if (PARTS / t).is_dir()] or ['the parts list']
        message = 'Parts: ' + ', '.join(names)
        # The path after `--` makes git commit only the parts, and leave
        # anything else here, staged or not, uncommitted.
        git('commit', '--quiet', '-m', message, '--', PARTS_REL)
        print(f'committed: {message}')

    # Pull only when GitHub has commits this computer has not. The pull's
    # autostash puts other changes back afterwards, but unstaged (tried
    # 2026-12-01), so it is not run when there is nothing to pull.
    git('fetch', '--quiet', 'origin', BRANCH)
    behind = git('merge-base', '--is-ancestor', f'origin/{BRANCH}', 'HEAD',
                 check=False).returncode != 0
    pull = git('pull', '--rebase', '--autostash', 'origin', BRANCH,
               check=False) if behind else None
    if pull is not None and pull.returncode != 0:
        raise Stop('Not sent: someone else changed the same files on GitHub, '
                   'and git could not put the two together.\n'
                   f'{pull.stderr or pull.stdout}\n'
                   'Your commit is safe. To go back to how things were before '
                   'the pull, paste this and press Enter:\n'
                   f'  {here("git rebase --abort")}')
    push = git('push', 'origin', f'HEAD:{BRANCH}', check=False)
    if push.returncode != 0:
        raise Stop('Not sent: GitHub refused the push.\n'
                   f'{push.stderr or push.stdout}\n'
                   'Your commit is saved here. To sign this computer in to '
                   'GitHub: README.md, "Set it up on your computer, once". '
                   'Then paste this and press Enter:\n'
                   f'  {here("scripts/parts.py publish")}')
    site, repo = site_urls()
    print(f'\nSent. The website updates in a minute or two:\n'
          f'  {site}/reproduce/parts/\n'
          f'Its progress: {repo}/actions\n'
          f'The station computer\'s offline copy updates only when someone '
          f'pastes this into a terminal there\n(it needs internet):\n'
          f'  cd ~/arm_manual && git pull && scripts/install-offline.sh --build')
    return 0


def main():
    parser = argparse.ArgumentParser(
        description='Add part files to the manual, and publish them.',
        epilog='See docs/reproduce/add-a-part.md.')
    sub = parser.add_subparsers(dest='command', required=True)
    add = sub.add_parser('add', help='copy files into a part\'s folder')
    add.add_argument('--name',
                     help='the part\'s name, e.g. "Moon rock (small)"; '
                          'asked for if left out')
    add.add_argument('--about', help='a sentence saying what it is')
    add.add_argument('files', nargs='+', help='files, or folders of files')
    sort = sub.add_parser('sort', help='file a download among the parts '
                          'by matching names')
    sort.add_argument('--dry-run', action='store_true',
                      help='say where each file would go, and copy nothing')
    sort.add_argument('files', nargs='+', help='files, or folders of files')
    sub.add_parser('refresh', help='rewrite the download tables and the list')
    publish = sub.add_parser('publish', help='check, commit the parts, and push')
    publish.add_argument('--yes', action='store_true',
                         help='do not ask before publishing')
    args = parser.parse_args()
    try:
        if args.command == 'add':
            return cmd_add(args) or 0
        if args.command == 'sort':
            return cmd_sort(args)
        if args.command == 'refresh':
            return cmd_refresh(args)
        return cmd_publish(args)
    except Stop as stop:
        print(stop, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
