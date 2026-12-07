Getting started
===============

Installation
------------

``doxtr_music`` is a standard Sphinx extension.  Add it to the ``extensions``
list in ``conf.py``::

   extensions = [
       # ...
       "doxtr_music",
   ]

If `doxtr-pdf-layout-core <https://github.com/doxtr/doxtr-pdf-layout-core>`_ is
installed it is **auto-loaded** and its semantic palette/fonts are picked up
automatically — you do **not** have to list it before ``doxtr_music`` (see
:ref:`music-theme-integration`).  It is never a hard dependency.

Writing a song
--------------

A ``.. song::`` directive takes a `ChordPro`_ body.  The two building blocks are
**inline chords** and **directives**.

Inline chords
~~~~~~~~~~~~~

A chord in ``[square brackets]`` is positioned above the lyric character that
immediately follows it::

   .. song::

      [G]Amazing [G7]grace how [C]sweet the [G]sound

The chord is *display-only* and non-selectable; copying the rendered lyrics
yields the clean lyric text (``Amazing grace how sweet the sound``), never the
chord glyphs — in HTML and EPUB alike.

Directives (metadata + sections)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A ``{directive}`` on its own line sets metadata or opens/closes a section:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Directive
     - Meaning
   * - ``{title: ...}``
     - Song title (rendered as the song heading).
   * - ``{key: ...}`` / ``{tempo: ...}`` / ``{capo: ...}`` / ``{artist: ...}`` / …
     - Song metadata, rendered as a ``Label: value`` block.  Any key you use is
       shown; known keys get a friendly label, unknown keys are title-cased.
   * - ``{start_of_verse}`` / ``{sov}``
     - Open a *verse* section (label ``Verse``).
   * - ``{start_of_chorus}`` / ``{soc}``
     - Open a *chorus* section (label ``Chorus``).
   * - ``{start_of_bridge}`` / ``{sob}``
     - Open a *bridge* section (label ``Bridge``).
   * - ``{start_of_<kind>}``
     - Open a **custom** section of any kind, e.g. ``{start_of_intro}`` or
       ``{start_of_highlight}`` (label defaults to the kind, title-cased).
   * - ``{start_of_verse: My Label}``
     - Open a section with an explicit label.
   * - ``{end_of_verse}`` / ``{eov}`` / ``{end_of_<kind>}``
     - Close the current section.
   * - ``{singer: X}``
     - Switch the active singer/voice for multi-singer songs
       (see :doc:`configuration`).
   * - ``{comment: ...}`` / ``{c: ...}``
     - A comment line (never a section label).

Metadata that is not rendered but affects processing:

* ``{transpose: N}`` — a source-level transpose (a directive option overrides it).

Full worked example
--------------------

.. song::

   {title: Amazing Grace}
   {key: G}
   {tempo: 90 BPM}
   {start_of_verse}
   [G]Amazing [G7]grace how [C]sweet the [G]sound
   That [G]saved a [D]wretch like [G]me
   {end_of_verse}
   {start_of_chorus}
   [C]Praise [G]God, praise [D]God
   {end_of_chorus}

Output formats
--------------

Every song renders in **HTML**, **LaTeX/PDF** and **EPUB** from a single source.
Some format-specific notes:

* **HTML** — chords are real, non-selectable spans absolutely positioned above
  the lyric line; per-element typography rides scoped CSS + inline styles.
* **LaTeX/PDF** — chords stack over lyrics via backend-neutral ``\dm`` macros;
  named fonts require a fontspec engine (LuaLaTeX/XeLaTeX), which the theme
  provides.
* **EPUB** — a reflow-safe two-row ``<pre>`` (chord row above lyric row) so the
  layout survives e-reader reflow; font sizes must be relative.

.. _ChordPro: https://www.chordpro.org/
