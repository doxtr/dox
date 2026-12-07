Styling guide
=============

This guide shows common styling tasks.  See :doc:`configuration` for the full
list of elements, attributes and allowed values.

Global vs per-song
------------------

* **Global** — set ``doxtr_music_typography`` in ``conf.py``; it applies to
  every song in the project.
* **Per-song** — use ``:<element>-<prop>:`` directive options; they override the
  global config for that one song, e.g.::

     .. song::
        :chord-color: #b00020
        :lyrics-size: large
        :title-background: #eef

Fonts
-----

Any element's ``font`` may be a generic family or a **named font**.  Named fonts
render in PDF only under a fontspec engine (LuaLaTeX/XeLaTeX — which
``doxtr-pdf-layout-core`` uses) and must be installed on the build host::

   doxtr_music_typography = {
       "lyrics":        {"font": "Lato"},
       "chord":         {"font": "Anton"},
       "title":         {"font": "Kavoon"},
       "metadata":      {"font": "Sirin Stencil"},
       "section-title": {"font": "Dekko"},
   }

In HTML/EPUB the family name is emitted as ``font-family``; provide the web font
(e.g. via the theme) for it to display in a browser.

Highlighting a line (marker effect)
-----------------------------------

A ``background`` on a ``section-<kind>-body`` element highlights that section's
lyric words, like a yellow marker.  Put the line in its own custom section::

   # conf.py
   doxtr_music_typography = {
       "section-highlight-body": {"background": "#fff59d"},
   }

.. code-block:: rst

   .. song::

      {title: Marked}
      {start_of_verse}
      [C]Plain [Am]line
      {end_of_verse}
      {start_of_highlight}
      [F]Line [G]here two
      {end_of_highlight}

Per-section-kind styling
------------------------

Style verse/chorus/bridge (or any custom kind) independently.  Per-kind cells
fall back to the generic ``section-title``/``section-body`` for unset
attributes::

   doxtr_music_typography = {
       "section-title":        {"color": "#555"},          # all sections
       "section-chorus-title": {"background": "#eaffea"},  # chorus only
       "section-verse-body":   {"size": "0.98em"},         # verse body only
   }

Per-metadata-key styling
------------------------

Metadata rows (``Key``, ``Tempo``, …) render as a ``Label: value`` block.  Style
all of them with ``metadata`` and individual keys with ``meta-<key>``::

   doxtr_music_typography = {
       "metadata":   {"size": "0.9em"},                     # all rows
       "meta-tempo": {"color": "#00a", "font": "monospace"},# Tempo row
       "meta-key":   {"color": "#0a0"},                     # Key row
   }

Multi-singer colors
-------------------

Attribute lines to singers with ``{singer: X}`` and map ids to colors::

   # global
   doxtr_music_singer_colors = {"A": "#1a6e1a", "B": "#1a3d7a"}

.. code-block:: rst

   .. song::
      :singer-colors: A: #1a6e1a, B: #1a3d7a

      {start_of_verse}
      {singer: A}
      [C]Hello [Am]world
      {singer: B}
      [F]Goodbye [G]now
      {end_of_verse}

The singer color wins over the typography chord/lyric **color**; font and size
still apply.  Singer colors accept the same value forms as any other color — a
static hex, an xcolor name, or a ``dd:`` expression — and are dark-mode adapted
like everything else.

WCAG Contrast Across Light & Dark Themes
----------------------------------------

To keep chords and Roman numerals legible against both light and dark page
backgrounds across HTML, PDF, and EPUB, bind colors to contrast-verified
``dd:`` tokens (such as ``dd:secondary:contrast:fg:page``):

.. code-block:: python

   doxtr_music_typography = {
       "chord":         {"color": "dd:secondary:contrast:fg:page"},
       "title":         {"color": "dd:primary"},
       "section-title": {"color": "dd:primary"},
       "roman":         {"color": "dd:secondary:contrast:fg:page"},
   }
