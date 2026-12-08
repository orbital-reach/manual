/* The PDF button at the top of every page: the whole manual as one PDF
   file, with a contents list, to save or print.

   GitHub makes the file each time it rebuilds the website
   (scripts/make_pdf.py, run by .github/workflows/docs.yml) and puts it
   beside the home page, as orbital-reach-manual.pdf. The station
   computer's copy fetches it from the website (scripts/install-offline.sh).
   A preview on your own computer (zensical serve) has no PDF unless you
   make one: HOW-TO-EDIT.md, section 12.

   Styling is in stylesheets/extra.css, under "The PDF button". */

(function () {
  'use strict';

  var FILE = 'orbital-reach-manual.pdf';
  // Lucide's file-down, like the theme's other icons.
  var ICON =
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" ' +
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" ' +
    'stroke-linejoin="round" aria-hidden="true">' +
    '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/>' +
    '<path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M12 18v-6"/>' +
    '<path d="m9 15 3 3 3-3"/></svg>';

  function add() {
    var title = document.querySelector('.md-header__title');
    // The logo links to the home page, which the PDF sits beside.
    var logo = document.querySelector('a.md-logo');
    if (!title || !logo || document.querySelector('.pdf-button')) return;
    var button = document.createElement('a');
    button.className = 'md-header__button pdf-button';
    button.href = new URL(FILE, logo.href).href;
    button.target = '_blank';
    button.rel = 'noopener';
    button.title = 'The whole manual as one PDF file, to save or print';
    button.innerHTML = ICON + '<span>PDF</span>';
    title.insertAdjacentElement('afterend', button);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', add);
  } else {
    add();
  }
})();
