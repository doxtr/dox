Inline roles
============

Inline roles let you mention musical objects in running prose without leaving
the paragraph.  All three render in HTML, LaTeX/PDF and EPUB.

.. list-table::
   :header-rows: 1
   :widths: 22 30 48

   * - Role
     - Example
     - Meaning
   * - ``:chord:``
     - ``:chord:`Am7```
     - A chord name in prose, styled with the *chord* typography (but as
       ordinary, selectable inline text — not a positioned song chord).
   * - ``:key:``
     - ``:key:`G```
     - A key name in prose, localized to the configured chord system.
   * - ``:roman:``
     - ``:roman:`IV```
     - A functional Roman numeral in prose.

Example
-------

Running prose can mention a :chord:`Am7` chord, a :key:`G` key, or a Roman
numeral :roman:`IV` without leaving the paragraph.
