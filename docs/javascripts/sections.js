/* Numbers each page's sections and lets them fold.

   On a page with two or more ## headings, each ## gets a number (1, 2, 3)
   and each ### under it a letter (2a, 2b), on the page and in the "On this
   page" list. Clicking a heading folds its section away; clicking it again
   opens it. Every section starts open.

   The Markdown is untouched: nobody types the numbers, and a heading added
   or moved renumbers the rest. A page turns the numbers off (keeping the
   folds) with a class on its title line:

       # The control panel { .no-section-numbers }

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

  function numberSpan(text) {
    var span = document.createElement('span');
    span.className = 'fold-num';
    span.textContent = text;
    return span;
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
        // number | words, so a long entry wraps under its words
        var label = link.querySelector('.md-ellipsis') || link;
        var words = document.createElement('span');
        while (label.firstChild) words.appendChild(label.firstChild);
        label.appendChild(numberSpan(number));
        label.appendChild(words);
        label.classList.add('fold-numbered');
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

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
