/* Numbers each page's sections and lets them fold, and numbers the menu.

   On a page with two or more ## headings, each ## gets a number (1, 2, 3)
   and each ### under it a letter (2a, 2b), on the page and in the "On this
   page" list. Clicking a heading folds its section away; clicking it again
   opens it. Every section starts open.

   In the menu on the left, every entry after Home gets a number (3 Running
   the Exhibit), each entry inside a section a letter (3a Startup, Missions
   and Shutdown), and each page inside such a group a number again (3a1
   Daily Startup), in the
   order of `nav` in zensical.toml. These numbers are not the page's own
   section numbers.

   The Markdown is untouched: nobody types the numbers, and a heading added
   or moved renumbers the rest. A page turns the numbers off (keeping the
   folds) with a class on its title line:

       # Control Panel { .no-section-numbers }

   Styling is in stylesheets/extra.css, under "Sections that fold". */

(function () {
  'use strict';

  // The page's own content ends where these begin.
  var NOT_CONTENT = '.md-source-file, .md-feedback, #__comments';

  function letters(n) {
    // 1 -> a, 26 -> z, 27 -> aa
    var s = '';
    for (; n > 0; n = Math.floor((n - 1) / 26)) {
      s = String.fromCharCode(97 + (n - 1) % 26) + s;
    }
    return s;
  }

  function numberSpan(text, kind) {
    var span = document.createElement('span');
    span.className = 'fold-num' + (kind ? ' fold-num--' + kind : '');
    span.textContent = text;
    return span;
  }

  // number | words, so a long entry in a list wraps under its words
  function prefixLabel(label, number, kind) {
    var words = document.createElement('span');
    while (label.firstChild) words.appendChild(label.firstChild);
    label.appendChild(numberSpan(number, kind));
    label.appendChild(words);
    label.classList.add('fold-numbered');
  }

  function setOpen(fold, open) {
    if (open) {
      fold.body.removeAttribute('hidden');
    } else {
      // until-found is there so the browser's Find (Ctrl+F) can reach the
      // text and open the section, where the browser supports it (not yet
      // tried here, 2026-12-05). A browser that does not know the value
      // reads it as plain `hidden`.
      fold.body.setAttribute('hidden', 'until-found');
    }
    fold.button.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  function makeFold(heading, number) {
    var body = document.createElement('div');
    body.className = 'fold-body';
    body.id = 'fold-' + heading.id;

    // The heading stays a heading. The button is the arrow in the margin
    // beside it, for the keyboard and screen readers; a click anywhere on the
    // heading does the same.
    var words = (heading.textContent || '').replace(/¶\s*$/, '').trim();
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'fold-toggle';
    button.setAttribute('aria-controls', body.id);
    button.setAttribute('aria-label', words);
    if (number) {
      // a real space, so a copied heading (and a screen reader) has it too
      heading.insertBefore(document.createTextNode(' '), heading.firstChild);
      heading.insertBefore(numberSpan(number), heading.firstChild);
    }
    heading.insertBefore(button, heading.firstChild);
    heading.classList.add('fold-heading');
    heading.parentNode.insertBefore(body, heading.nextSibling);

    var fold = { heading: heading, button: button, body: body };
    // The button's own clicks (and Enter or Space on it) arrive here too.
    heading.addEventListener('click', function (e) {
      var el = e.target.nodeType === 1 ? e.target : e.target.parentElement;
      if (el.closest('a')) return;                    // the permalink, a link
      if (String(window.getSelection()).length > 0 &&
          el !== button) return;                      // selecting its words
      setOpen(fold, fold.body.hasAttribute('hidden'));
    });
    // Find opened it: the browser has removed `hidden` already.
    body.addEventListener('beforematch', function () {
      button.setAttribute('aria-expanded', 'true');
    });
    setOpen(fold, true);

    if (number) {
      var sel = '.md-nav--secondary a.md-nav__link[href="#' +
        (window.CSS && CSS.escape ? CSS.escape(heading.id) : heading.id) + '"]';
      document.querySelectorAll(sel).forEach(function (link) {
        prefixLabel(link.querySelector('.md-ellipsis') || link, number);
      });
    }
    return fold;
  }

  function init() {
    var article = document.querySelector('article.md-content__inner');
    if (!article) return;
    if (article.querySelectorAll(':scope > h2').length < 2) return;
    var title = article.querySelector(':scope > h1');
    var numbered = !(title && title.classList.contains('no-section-numbers'));

    var folds = [];
    var section = null;     // the open ## section's body
    var subsection = null;  // the open ### section's body, inside it
    var n2 = 0, n3 = 0;
    var nodes = Array.prototype.slice.call(article.childNodes);
    for (var i = 0; i < nodes.length; i++) {
      var node = nodes[i];
      if (node.nodeType === 1 && node.matches(NOT_CONTENT)) break;
      if (node.nodeName === 'H2') {
        n2 += 1; n3 = 0;
        var f2 = makeFold(node, numbered ? String(n2) : '');
        folds.push(f2);
        section = f2.body; subsection = null;
      } else if (node.nodeName === 'H3' && section) {
        n3 += 1;
        section.appendChild(node);
        var f3 = makeFold(node, numbered ? n2 + letters(n3) : '');
        folds.push(f3);
        subsection = f3.body;
      } else if (subsection) {
        subsection.appendChild(node);
      } else if (section) {
        section.appendChild(node);
      }
    }

    // Open whatever hides an element: the sections around it, and its own
    // section when it is a heading. True when anything opened.
    function reveal(el) {
      var opened = false;
      folds.forEach(function (fold) {
        var hides = fold.body.contains(el) || fold.heading === el;
        if (hides && fold.body.hasAttribute('hidden')) {
          setOpen(fold, true);
          opened = true;
        }
      });
      return opened;
    }

    function targetOf(hash) {
      if (!hash || hash.length < 2) return null;
      var id = hash.slice(1);
      try { id = decodeURIComponent(id); } catch (err) { /* keep it as is */ }
      var el = document.getElementById(id);
      return el && article.contains(el) ? el : null;
    }

    // A link to a place on this page (the "On this page" list, or a link in
    // the text): open its section before the browser scrolls to it.
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href*="#"]');
      if (!a || a.href.split('#')[0] !== location.href.split('#')[0]) return;
      var el = targetOf(a.hash);
      if (el) reveal(el);
    });
    // Back and Forward, and an address typed with a #.
    window.addEventListener('hashchange', function () {
      var el = targetOf(location.hash);
      if (el && reveal(el)) el.scrollIntoView();
    });
  }

  // The words of an entry's own links in the menu: the page's link, a
  // section's name, and on a phone the current page's second link (the one
  // that opens its "On this page" list). Not the entries under it.
  function ownLabels(item) {
    var labels = [];
    item.querySelectorAll(':scope > .md-nav__link, ' +
                          ':scope > .md-nav__container > .md-nav__link')
      .forEach(function (link) {
        var label = link.querySelector(':scope > .md-ellipsis');
        if (label) labels.push(label);
      });
    return labels;
  }

  // A phone shows a section's or a group's name over its pages: number it
  // too.
  function numberTitle(sub, number) {
    var title = sub.querySelector(':scope > .md-nav__title');
    if (!title) return;
    var words = Array.prototype.filter.call(title.childNodes, function (c) {
      return c.nodeType === 3 && c.textContent.trim();
    })[0];
    if (words) title.insertBefore(numberSpan(number, 'menu'), words);
  }

  // The entries inside a section (depth 1) get a letter after its number
  // (3a), and the pages inside a group of a section (depth 2) a number after
  // the group's (3a1).
  function numberPages(sub, prefix, depth) {
    var k = 0;
    sub.querySelectorAll(':scope > .md-nav__list > .md-nav__item')
      .forEach(function (page) {
        k += 1;
        var number = prefix + (depth % 2 ? letters(k) : String(k));
        ownLabels(page).forEach(function (label) {
          prefixLabel(label, number, depth > 1 ? 'menu-subpage' : 'menu-page');
        });
        // A group: its own pages. Not a page's "On this page" list.
        var group = page.querySelector(':scope > nav.md-nav:not(.md-nav--secondary)');
        if (!group) return;
        numberTitle(group, number);
        numberPages(group, number, depth + 1);
      });
  }

  function numberMenu() {
    var list = document.querySelector('.md-nav--primary > .md-nav__list');
    if (!list) return;
    var logo = document.querySelector('a.md-logo');
    var home = logo ? logo.href : null;
    var tabNumbers = {};
    var n = 0;
    list.querySelectorAll(':scope > .md-nav__item').forEach(function (item) {
      var link = item.querySelector(':scope > a.md-nav__link, ' +
                                    ':scope > .md-nav__container > a.md-nav__link');
      if (link && link.href === home) return;         // Home: the cover
      n += 1;
      var number = String(n);
      ownLabels(item).forEach(function (label) {
        prefixLabel(label, number, 'menu');
      });
      if (link) tabNumbers[link.href] = number;

      // A section's pages. Not the current page's own "On this page" list,
      // which a phone shows here too.
      var sub = item.querySelector(':scope > nav.md-nav:not(.md-nav--secondary)');
      if (!sub) return;
      numberTitle(sub, number);
      numberPages(sub, number, 1);
    });
    // Tabs across the top, if they are ever turned on: the same numbers.
    document.querySelectorAll('a.md-tabs__link').forEach(function (tab) {
      var number = tabNumbers[tab.href];
      if (number) tab.insertBefore(numberSpan(number), tab.firstChild);
    });
  }

  function start() {
    numberMenu();
    init();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', start);
  } else {
    start();
  }
})();
