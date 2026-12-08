#!/usr/bin/env python3
"""Make the whole manual into one PDF file, with a contents list.

The PDF button at the top of every page (docs/javascripts/pdf-button.js)
opens the file this writes, site/orbital-reach-manual.pdf. GitHub makes it
each time it rebuilds the website (.github/workflows/docs.yml), straight
after the build. To make it on this computer (HOW-TO-EDIT.md section 12):

    cd ~/arm_manual
    env -u PYTHONPATH .venv/bin/zensical build --clean
    env -u PYTHONPATH .venv/bin/python scripts/make_pdf.py

It needs Playwright, with its Chromium, and pypdf, at the versions
docs.yml installs; HOW-TO-EDIT.md section 12 says how to install them.

How it is made:

1. The menu is read from `nav` in zensical.toml and numbered the way
   docs/javascripts/sections.js numbers the website's menu (3, 3a, 3a1).
   Those numbers are checked against the menu Chromium draws.
2. site/ is served on a local port, and each page is opened in a headless
   Chromium, so sections.js numbers its sections as on the website. Each
   page's text is taken from there.
3. The pages are put together into one long page: Home as the cover, then
   the contents, then every page in the menu's order, each starting on a
   new sheet. A link to another page becomes a link inside the PDF; a link
   to a file, such as a part's STL, goes to the website.
4. Chromium prints it. The contents' page numbers are not known until it
   has, so it is printed with zeros first, the PDF is read back to find
   the sheet each page starts on, and it is printed again with those,
   until the numbers read back are the numbers printed.
5. pypdf adds bookmarks in the menu's shape, which a PDF reader shows in
   its side panel.

What does not come out right is printed as a WARNING line (and, on
GitHub, as a warning on the build's page), and the PDF is still made.
"""

import argparse
import datetime
import functools
import http.server
import io
import logging
import os
import re
import sys
import threading
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF_NAME = 'orbital-reach-manual.pdf'
DOC_PATH = '/__manual_pdf__.html'   # the joined page, served from memory

try:
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader, PdfWriter
except ImportError as e:
    sys.exit(f'make_pdf: {e.name} is not installed. Paste these lines, then run this '
             'again:\n\n'
             '  cd ~/arm_manual\n'
             '  env -u PYTHONPATH .venv/bin/pip install playwright==1.65.3 pypdf==7.3.0\n'
             '  env -u PYTHONPATH .venv/bin/python -m playwright install --only-shell chromium\n')

WARNINGS = []
# pypdf notes that Chromium's PDFs count their objects a few short
# ("Object count ... exceeds defined trailer size"); the file it writes is
# counted right.
logging.getLogger('pypdf').setLevel(logging.ERROR)


def warn(text):
    WARNINGS.append(text)
    print(f'WARNING: {text}', flush=True)
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        print(f'::warning title=Manual PDF::{text}', flush=True)


# --- 1. The menu -----------------------------------------------------------

def letters(n):
    """1 -> a, 26 -> z, 27 -> aa, as sections.js does."""
    s = ''
    while n > 0:
        n, r = divmod(n - 1, 26)
        s = chr(97 + r) + s
    return s


class Entry:
    """One entry of the menu: a page, a section (its own page optional) or a group."""

    def __init__(self, title, number, depth):
        self.title = title
        self.number = number      # '3a1'; '' for Home
        self.depth = depth        # 0 for the menu's top level
        self.md = None            # docs/ path of its page, if it has one
        self.url = None           # an entry that is a link to another website
        self.children = []
        self.path = []            # the entries above it, top first

    @property
    def label(self):
        return f'{self.number} {self.title}'.strip()

    @property
    def key(self):
        """The page's path in site/: a/b.md is built as a/b.html."""
        return re.sub(r'\.md$', '.html', self.md) if self.md else None

    @property
    def anchor(self):
        return 'p-' + self.key[:-len('.html')].replace('/', '__') if self.md else None

    def walk(self):
        yield self
        for c in self.children:
            yield from c.walk()

    def first_page(self):
        """The entry whose page this entry's contents line points to."""
        for e in self.walk():
            if e.md:
                return e
        return None


def make_entry(title, value, number, depth, above):
    e = Entry(title, number, depth)
    e.path = above
    if isinstance(value, str):
        if re.match(r'[a-z]+://', value):
            e.url = value
        else:
            e.md = value
        return e
    k = 0
    for child in value:
        if isinstance(child, str):      # a section's own page (navigation.indexes)
            e.md = child
            continue
        (ctitle, cvalue), = child.items()
        k += 1
        # sections.js: a letter at odd depths (3a), a number at even (3a1).
        cnum = number + (letters(k) if (depth + 1) % 2 else str(k))
        e.children.append(make_entry(ctitle, cvalue, cnum, depth + 1, above + [e]))
    return e


def read_menu(config):
    """(home, top-level entries) from zensical.toml's nav."""
    home, top, n = None, [], 0
    for item in config['project']['nav']:
        (title, value), = item.items()
        if value == 'index.md':         # Home: the cover, with no number
            home = make_entry(title, value, '', 0, [])
            continue
        n += 1
        top.append(make_entry(title, value, str(n), 0, []))
    return home, top


# --- 2. Serving site/ ------------------------------------------------------

class Handler(http.server.SimpleHTTPRequestHandler):
    joined = b''

    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path.split('?')[0] == DOC_PATH:
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(Handler.joined)))
            self.end_headers()
            self.wfile.write(Handler.joined)
            return
        super().do_GET()


def serve(site):
    server = http.server.ThreadingHTTPServer(
        ('127.0.0.1', 0), functools.partial(Handler, directory=str(site)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f'http://127.0.0.1:{server.server_address[1]}/'


# --- In the browser ----------------------------------------------------------

# The menu's numbered labels as sections.js wrote them, in order.
MENU_JS = r"""
() => {
  const seen = new Set(), out = [];
  for (const e of document.querySelectorAll('.md-nav--primary .md-ellipsis')) {
    if (!e.querySelector('.fold-num')) continue;
    const t = e.textContent.replace(/\s+/g, ' ').trim();
    if (!seen.has(t)) { seen.add(t); out.push(t); }
  }
  return out;
}
"""

# The theme's styles, and the attributes that choose its colours.
HEAD_JS = r"""
() => {
  const abs = (v) => new URL(v, location.href).href;
  const head = [...document.querySelectorAll('head link[rel~="stylesheet"], head style')]
    .map((e) => {
      const x = e.cloneNode(true);
      if (x.getAttribute('href')) x.setAttribute('href', abs(x.getAttribute('href')));
      return x.outerHTML;
    }).join('\n');
  const attrs = (el) => [...el.attributes]
    .map((a) => `${a.name}="${a.value.replace(/&/g, '&amp;').replace(/"/g, '&quot;')}"`)
    .join(' ');
  return {head, html: attrs(document.documentElement), body: attrs(document.body)};
}
"""

# One page's text, made to sit inside the joined page: its ids prefixed so
# two pages' "#what-you-need" stay apart, links between pages made links
# inside the PDF, everything else made absolute.
PAGE_JS = r"""
([prefix, number, anchors, siteUrl]) => {
  const art = document.querySelector('article.md-content__inner');
  if (!art) return null;
  const c = art.cloneNode(true);
  // The website's own buttons, and what sections.js says ends the content.
  c.querySelectorAll('#__skip, .md-content__button, a.headerlink, .md-source-file, ' +
                     '.md-feedback, #__comments, .fold-toggle, .md-clipboard, script')
    .forEach((e) => e.remove());
  c.querySelectorAll('.fold-body[hidden]').forEach((e) => e.removeAttribute('hidden'));
  c.querySelectorAll('details').forEach((d) => d.setAttribute('open', ''));
  // A drawing's own ids (gradients, <use>) stay as they are.
  c.querySelectorAll('[id]').forEach((e) => { if (!e.closest('svg')) e.id = prefix + e.id; });
  c.querySelectorAll('label[for]').forEach(
    (l) => l.setAttribute('for', prefix + l.getAttribute('for')));
  // Tabs are radio buttons: one name per set, which must not meet another page's.
  c.querySelectorAll('input[name]').forEach(
    (i) => i.setAttribute('name', prefix + i.getAttribute('name')));
  for (const a of c.querySelectorAll('a[href]')) {
    const raw = a.getAttribute('href');
    if (/^(mailto|tel|javascript):/i.test(raw)) continue;
    const u = new URL(raw, location.href);
    if (u.origin !== location.origin) continue;       // another website
    let p = decodeURIComponent(u.pathname.replace(/^\//, ''));
    if (p === '' || p.endsWith('/')) p += 'index.html';
    const frag = decodeURIComponent(u.hash.slice(1));
    if (anchors[p]) {
      a.setAttribute('href', '#' + anchors[p] + (frag ? '--' + frag : ''));
    } else {                                           // a file, not a page
      a.setAttribute('href', siteUrl + u.pathname.replace(/^\//, '') + u.search + u.hash);
    }
  }
  for (const [sel, attr] of [['img', 'src'], ['source', 'src'], ['object', 'data'],
                             ['video', 'src'], ['video', 'poster'], ['audio', 'src']]) {
    for (const e of c.querySelectorAll(sel + '[' + attr + ']')) {
      e.setAttribute(attr, new URL(e.getAttribute(attr), location.href).href);
    }
  }
  c.querySelectorAll('img[srcset], source[srcset]').forEach((e) => e.removeAttribute('srcset'));
  c.querySelectorAll('img[loading]').forEach((e) => e.removeAttribute('loading'));
  const h1 = c.querySelector('h1');
  if (h1 && number) {
    const s = document.createElement('span');
    s.className = 'pdf-num';
    s.textContent = number;
    h1.prepend(s);
  }
  return c.innerHTML;
}
"""

# Waits for every picture and font, and returns the pictures that failed.
SETTLE_JS = r"""
async () => {
  await document.fonts.ready;
  const bad = await Promise.all([...document.images].map(
    (i) => i.decode().then(() => null, () => i.getAttribute('src'))));
  return bad.filter((s) => s);
}
"""

# Links to a place no page has: pointed at the top of their page instead.
ANCHORS_JS = r"""
() => {
  const bad = [];
  for (const a of document.querySelectorAll('a[href^="#"]')) {
    const id = decodeURIComponent(a.getAttribute('href').slice(1));
    if (!id || document.getElementById(id)) continue;
    const page = id.split('--')[0];
    const host = a.closest('.pdf-chapter');
    bad.push(`${host ? host.id : '?'}: #${id}`);
    a.setAttribute('href', document.getElementById(page) ? '#' + page : '#pdf-contents');
  }
  return bad;
}
"""

FILL_JS = r"""
(pages) => {
  if (!Object.keys(pages).length) return;    // the first print keeps its zeros
  for (const e of document.querySelectorAll('.pdf-toc__page[data-target]')) {
    e.textContent = pages[e.dataset.target] || '';
  }
}
"""


# --- 3. The joined page --------------------------------------------------------

PDF_CSS = """
.pdf-chapter { break-before: page; }
.pdf-chapter:first-child { break-before: auto; }
.md-typeset .pdf-path {
  color: var(--md-default-fg-color--light);
  font-size: .64rem;
  margin: 0 0 .6em;
}
.md-typeset .pdf-num {
  color: var(--md-default-fg-color--light);
  font-variant-numeric: tabular-nums;
  margin-right: .45em;
}
.md-typeset h1, .md-typeset h2, .md-typeset h3, .md-typeset h4,
.md-typeset .admonition-title, .md-typeset summary { break-after: avoid; }
.md-typeset img { max-height: 8.6in; width: auto; }
.md-typeset img, .md-typeset figure, .md-typeset tr { break-inside: avoid; }
/* Home's cards whole; a tab's name on the sheet with what it names. */
.md-typeset .grid.cards > ul > li, .md-typeset .grid > .card { break-inside: avoid; }
.md-typeset .tabbed-labels > label { break-after: avoid; }
/* A long command wraps rather than running off the paper. */
.md-typeset pre > code { white-space: pre-wrap; overflow-wrap: anywhere; }

.pdf-made { color: var(--md-default-fg-color--light); }
.md-typeset a.pdf-self { color: inherit; text-decoration: none; }
.md-typeset ol.pdf-toc { list-style: none; margin: 1em 0 0; padding: 0; }
.md-typeset ol.pdf-toc li { margin: 0; padding: 0; break-inside: avoid; }
.md-typeset .pdf-toc a {
  display: flex;
  align-items: baseline;
  color: inherit;
  text-decoration: none;
  padding: .12em 0;
}
.md-typeset .pdf-toc .pdf-toc__num {
  flex: none;
  min-width: 2.6em;
  color: var(--md-default-fg-color--light);
  font-variant-numeric: tabular-nums;
}
.md-typeset .pdf-toc .pdf-toc__dots {
  flex: 1;
  border-bottom: 1px dotted var(--md-default-fg-color--lighter);
  margin: 0 .5em;
  min-width: 1em;
}
.md-typeset .pdf-toc .pdf-toc__page {
  flex: none;
  min-width: 1.8em;
  text-align: right;
  font-variant-numeric: tabular-nums;
}
.md-typeset .pdf-toc .depth-0 { font-weight: 700; margin-top: .55em; }
.md-typeset .pdf-toc .depth-1 { padding-left: 1.6em; }
.md-typeset .pdf-toc .depth-2 { padding-left: 3.2em; }
.md-typeset .pdf-toc .depth-3 { padding-left: 4.8em; }
"""

FOOTER = (
    '<div style="width: 100%; margin: 0 14mm; display: flex; justify-content: space-between; '
    'font-family: Inter, Helvetica, Arial, sans-serif; font-size: 8px; color: #777;">'
    '<span>{title}</span>'
    '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>'
    '</div>'
)


def esc(text):
    return (text.replace('&', '&amp;').replace('<', '&lt;')
                .replace('>', '&gt;').replace('"', '&quot;'))


def contents_html(top, made, site_url):
    shown = re.sub(r'^https?://|/$', '', site_url)     # orbital-reach.github.io/manual
    rows = []
    for t in top:
        for e in t.walk():
            first = e.first_page()
            if e.url:
                href, target = esc(e.url), ''
            elif first:
                href, target = '#' + first.anchor, first.anchor
            else:
                continue
            rows.append(
                f'<li class="depth-{e.depth}"><a href="{href}">'
                f'<span class="pdf-toc__num">{esc(e.number)}</span>'
                f'<span class="pdf-toc__title">{esc(e.title)}</span>'
                f'<span class="pdf-toc__dots"></span>'
                f'<span class="pdf-toc__page" data-target="{target}">000</span>'
                f'</a></li>')
    return (
        '<section class="pdf-chapter" id="pdf-contents">'
        # Chromium marks a place in the PDF only where a link goes, so the
        # heading links to itself, for the bookmark to find it.
        '<h1><a class="pdf-self" href="#pdf-contents">Contents</a></h1>'
        f'<p class="pdf-made">This copy was made on {esc(made)} from the website, '
        f'<a href="{esc(site_url)}">{esc(shown)}</a>, which always has the newest '
        'version of the manual.</p>'
        '<ol class="pdf-toc">' + '\n'.join(rows) + '</ol></section>')


def chapter_html(e, body):
    path = ' › '.join(p.label for p in e.path)
    head = f'<p class="pdf-path">{esc(path)}</p>' if path else ''
    return f'<section class="pdf-chapter" id="{e.anchor}">{head}{body}</section>'


# --- 4. Printing, and reading back --------------------------------------------

def pages_of(pdf, anchors):
    """The sheet (from 1) each anchor starts on, read from a PDF's destinations."""
    reader = PdfReader(io.BytesIO(pdf))
    dests = reader.named_destinations
    found = {}
    for a in anchors:
        # Chromium names each place for its element's id, as a PDF name: /id.
        d = dests.get('/' + a, dests.get(a))
        found[a] = reader.get_destination_page_number(d) + 1 if d is not None else None
    return found, len(reader.pages)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--site', type=Path, default=ROOT / 'site',
                    help='the built website (default: site/)')
    ap.add_argument('--out', type=Path, default=None,
                    help=f'where to write the PDF (default: <site>/{PDF_NAME})')
    args = ap.parse_args()
    site = args.site.resolve()
    out = (args.out or site / PDF_NAME).resolve()
    if not (site / 'index.html').is_file():
        sys.exit(f'make_pdf: {site}/index.html is not there. Build the website first:\n\n'
                 '  cd ~/arm_manual\n'
                 '  env -u PYTHONPATH .venv/bin/zensical build --clean\n')

    config = tomllib.loads((ROOT / 'zensical.toml').read_text(encoding='utf-8'))
    project = config['project']
    title = project['site_name']
    site_url = project['site_url'].rstrip('/') + '/'
    home, top = read_menu(config)
    entries = [e for t in top for e in t.walk()]
    pages = ([home] if home else []) + [e for e in entries if e.md]
    seen = set()
    for e in pages:
        if e.key in seen:
            warn(f'{e.md} is in the menu twice; the PDF has it once')
        seen.add(e.key)
    pages = [e for i, e in enumerate(pages) if e.key not in {p.key for p in pages[:i]}]
    anchors = {e.key: e.anchor for e in pages}
    today = datetime.date.today()
    made = f'{today:%B} {today.day}, {today.year}'

    server, base = serve(site)
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(color_scheme='light')
            page = ctx.new_page()

            # The menu's numbers, as the website draws them.
            page.goto(base + 'index.html', wait_until='networkidle')
            drawn = page.evaluate(MENU_JS)
            ours = [e.label for e in entries]
            if drawn != ours:
                extra = [x for x in drawn if x not in ours]
                missing = [x for x in ours if x not in drawn]
                warn('the contents numbers differ from the website menu\'s: '
                     f'only on the website {extra or "none"}, only here {missing or "none"}'
                     + ('' if extra or missing else ' (the same entries, in another order)'))
            shell = page.evaluate(HEAD_JS)

            # Every page's text.
            chapters = []
            for e in pages:
                page.goto(base + e.key, wait_until='networkidle')
                body = page.evaluate(PAGE_JS, [e.anchor + '--', e.number, anchors, site_url])
                if body is None:
                    warn(f'{e.key} has no page text (no <article>); left out')
                    continue
                chapters.append(chapter_html(e, body))
            print(f'read {len(chapters)} pages', flush=True)

            cover, rest = (chapters[0], chapters[1:]) if home else ('', chapters)
            joined = (
                f'<!doctype html><html {shell["html"]}><head><meta charset="utf-8">'
                f'<title>{esc(title)}</title>{shell["head"]}<style>{PDF_CSS}</style></head>'
                f'<body {shell["body"]}><div class="md-container"><main class="md-main">'
                '<div class="md-main__inner md-grid"><div class="md-content">'
                '<article class="md-content__inner md-typeset">'
                + cover + contents_html(top, made, site_url) + ''.join(rest)
                + '</article></div></div></main></div></body></html>')
            Handler.joined = joined.encode('utf-8')

            page.goto(base + DOC_PATH.lstrip('/'), wait_until='networkidle')
            for src in page.evaluate(SETTLE_JS):
                warn(f'a picture did not load: {src}')
            for bad in page.evaluate(ANCHORS_JS):
                warn('a link goes to a place no page has, so it goes to the top of '
                     f'its page: {bad}')

            targets = sorted({e.first_page().anchor for e in entries if e.first_page()}
                             | {'pdf-contents'})
            options = dict(
                format='Letter', print_background=True, tagged=True,
                margin={'top': '14mm', 'bottom': '16mm', 'left': '14mm', 'right': '14mm'},
                display_header_footer=True, header_template='<span></span>',
                footer_template=FOOTER.format(title=esc(title)))
            printed = {}
            for attempt in range(1, 6):
                page.evaluate(FILL_JS, {a: str(n) for a, n in printed.items() if n})
                pdf = page.pdf(**options)
                found, sheets = pages_of(pdf, targets)
                print(f'print {attempt}: {sheets} pages', flush=True)
                if found == printed:
                    break
                printed = found
            else:
                warn('the contents page numbers did not settle after 5 prints; '
                     'some may be one or two pages out')
            browser.close()
    finally:
        server.shutdown()

    lost = [a for a, n in printed.items() if n is None]
    if lost:
        warn(f'the PDF has no place for {lost}: their contents lines have no page number')

    # 5. Bookmarks.
    writer = PdfWriter(clone_from=PdfReader(io.BytesIO(pdf)))
    if home:
        writer.add_outline_item(title='Home', page_number=0)
    writer.add_outline_item(title='Contents', page_number=printed['pdf-contents'] - 1)

    def bookmark(e, parent):
        first = e.first_page()
        if not first or not printed.get(first.anchor):
            return
        item = writer.add_outline_item(title=e.label, page_number=printed[first.anchor] - 1,
                                       parent=parent, is_open=False)
        for c in e.children:
            bookmark(c, item)

    for t in top:
        bookmark(t, None)
    writer.page_mode = '/UseOutlines'
    writer.add_metadata({'/Title': title, '/Subject': project.get('site_description', ''),
                         '/Creator': 'scripts/make_pdf.py'})
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + '.part')
    with open(tmp, 'wb') as f:
        writer.write(f)
    os.replace(tmp, out)

    size = out.stat().st_size / 1e6
    print(f'wrote {out}: {sheets} pages, {size:.1f} MB, '
          f'{len(WARNINGS)} warning{"" if len(WARNINGS) == 1 else "s"}')


if __name__ == '__main__':
    main()
