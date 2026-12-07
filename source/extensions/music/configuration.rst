Configuration reference
=======================

Every ``doxtr_music`` configuration value, its default, its rebuild scope and
its allowed values.  Set these in ``conf.py``.

.. contents::
   :local:
   :depth: 1

Configuration values
---------------------

.. list-table::
   :header-rows: 1
   :widths: 26 10 10 54

   * - Key
     - Default
     - Scope
     - Allowed values / meaning
   * - ``doxtr_music_chord_system``
     - ``"english"``
     - ``env``
     - One of ``"english"``, ``"german"``, ``"italian"``, ``"hungarian"``,
       ``"roman"``.  Selects the chord-name notation.  An invalid value warns
       and falls back to ``"english"``.
   * - ``doxtr_music_roman_display``
     - ``"off"``
     - ``env``
     - One of ``"off"`` (chord name only), ``"replace"`` (numeral instead of the
       chord), ``"alongside"`` (chord name **and** numeral together).  Requires
       a song ``{key}``.  An invalid value warns and falls back to ``"off"``.
   * - ``doxtr_music_roman_format``
     - ``"{chord} ({roman})"``
     - ``env``
     - The ``alongside`` template.  Must contain both ``{chord}`` and
       ``{roman}`` and no other placeholder; a newline stacks the chord over the
       numeral.  An invalid template warns and falls back to the default.
   * - ``doxtr_music_index_page_format``
     - ``"{page}"``
     - ``env``
     - The page-number template for an alphabetical ``.. song-index::``
       (``:style: index``) in **LaTeX/PDF**.  Must contain exactly one ``{page}``
       placeholder and no other placeholder; ``"{page}"`` shows the bare number,
       ``"page {page}"`` reads ``page 12``.  The **whole** formatted phrase is a
       hyperlink to the song's page.  An invalid template warns and falls back
       to the default.  See :ref:`music-index-page-format`.
   * - ``doxtr_music_latex_package``
     - ``"songbook"``
     - ``env``
     - One of ``"songs"`` or ``"songbook"``.  Selects the LaTeX bridge backend
       fragment.  An unknown value falls back to ``"songbook"``.
   * - ``doxtr_music_latex_backend_path``
     - ``None``
     - ``env``
     - ``None`` or a directory path (str).  A user override directory for the
       LaTeX backend ``*.tex_t`` templates; wins over the packaged backends.
   * - ``doxtr_music_typography``
     - ``{}``
     - ``env``
     - A nested ``{element: {attribute: value}}`` dict — the full styling
       surface (see :ref:`music-typography-config` and :doc:`styling`).
   * - ``doxtr_music_singer_colors``
     - ``{}``
     - ``env``
     - A ``{singer_id: color}`` dict, e.g. ``{"A": "#1a6e1a", "B": "#1a3d7a"}``.
       Colors are ``#rgb``/``#rrggbb``, an xcolor name, or a ``dd:`` expression
       (see :ref:`music-dd-expressions`); they are dark-mode adapted like every
       other color.  A per-song ``:singer-colors:`` option overrides this.
   * - ``doxtr_music_theme_interop``
     - ``True``
     - ``env``
     - ``True`` / ``False``.  When ``True`` (and a theme is active), pull the
       theme's font/palette into the *theme tier* of the style merge.  ``False``
       disables the pickup even if a theme is present.
   * - ``doxtr_music_autoload_theme``
     - ``True``
     - ``env``
     - ``True`` / ``False``.  When ``True``, auto-load ``doxtr-pdf-layout-core``
       as an extension if it is installed (so it need not be listed before
       ``doxtr_music``).  Set ``False`` to opt out (e.g. a bare pdfLaTeX build).
   * - ``doxtr_music_chord_preprocess``
     - ``None``
     - ``env``
     - ``None``, a callable ``(chord: str, song_meta: dict) -> str``, or a
       dotted import path string ``"pkg.mod:func"``.  Rewrites each chord before
       transposition/rendering.
   * - ``doxtr_music_node_parsed``
     - ``None``
     - ``env``
     - ``None``, a callable ``(SongNode) -> None``, or a dotted path string.  A
       post-parse hook to inspect/adjust each parsed song node.
   * - ``doxtr_music_html_visit``
     - ``None``
     - ``html``
     - ``None``, a callable, or a dotted path string.  An HTML-only hook to
       inject custom markup (inside a copy-neutral wrapper).

.. note::

   *Rebuild scope* is Sphinx's incremental-build tag: ``env`` values invalidate
   the whole environment on change; ``html`` values only the HTML builder.
   Hooks accept a dotted path string (``"pkg.mod:func"``) so a non-picklable
   callable does not break parallel (``-j``) builds.

.. _music-typography-config:

``doxtr_music_typography`` — the styling surface
------------------------------------------------

A nested dict mapping an **element** to a dict of **attributes**::

   doxtr_music_typography = {
       "<element>": {"<attribute>": "<value>", ...},
       ...
   }

Attributes (any subset per element)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 18 82

   * - Attribute
     - Allowed values
   * - ``font``
     - A CSS font-family: a generic (``serif``, ``sans-serif``, ``monospace``)
       or a **named font** (``Lato``, ``Anton``, …).  Named fonts render in PDF
       only under a fontspec engine (LuaLaTeX/XeLaTeX, provided by the theme)
       and must be installed on the system.
   * - ``size``
     - A CSS size.  For EPUB it must be **relative** (``0.9em``, ``1.2em``,
       ``120%``); absolute units are downgraded to ``em`` with a warning.
   * - ``color``
     - A text color: ``#rgb`` / ``#rrggbb``, a known xcolor name, or a ``dd:``
       expression (see :ref:`music-dd-expressions`).
   * - ``background``
     - A background color (same forms as ``color``).  HTML/EPUB emit
       ``background-color``; LaTeX wraps block elements / highlighted lyric
       words in a ``\colorbox``.

Elements
~~~~~~~~

**Base elements** — the always-present song parts:

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Element
     - Styles
   * - ``title``
     - The song title.
   * - ``metadata``
     - The default style for **all** rendered metadata rows.
   * - ``chord``
     - Chord glyphs (song chords and ``:chord:`` prose chords).
   * - ``lyrics``
     - Lyric text.
   * - ``roman``
     - Roman-numeral glyphs.

**Section elements** — flexible per-section-kind styling:

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Element
     - Styles
   * - ``section-title``
     - The label of **every** section (default).
   * - ``section-body``
     - The body of **every** section (default).
   * - ``section-<kind>-title``
     - The label of a specific kind (``section-verse-title``,
       ``section-chorus-title``, or any custom kind).  Falls back per-attribute
       to ``section-title``.
   * - ``section-<kind>-body``
     - The body of a specific kind.  A ``background`` here highlights that
       section's lyric words (a marker-pen effect).  Falls back to
       ``section-body``.

**Metadata elements** — per-metadata-key styling:

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - Element
     - Styles
   * - ``metadata``
     - The default for all metadata rows.
   * - ``meta-<key>``
     - A specific metadata row, e.g. ``meta-tempo`` or ``meta-key`` (any key you
       use).  Falls back per-attribute to ``metadata``.

Example
~~~~~~~

::

   doxtr_music_typography = {
       "title":                {"color": "#1a3d7a", "background": "#eef"},
       "chord":                {"color": "#b00020", "font": "monospace"},
       "lyrics":               {"size": "1.05em"},
       "section-title":        {"color": "#555"},
       "section-chorus-title": {"color": "#0a6", "background": "#eaffea"},
       "section-verse-body":   {"size": "0.98em"},
       "metadata":             {"size": "0.9em"},
       "meta-tempo":           {"color": "#00a", "font": "monospace"},
   }

.. _music-roman-display:

Roman-numeral display
---------------------

Chords can display as functional **Roman numerals** (in the song's ``{key}``).
There are three modes, set globally with ``doxtr_music_roman_display`` or
per-song with ``:roman-display:``:

.. list-table::
   :header-rows: 1
   :widths: 16 84

   * - Mode
     - Result (chord ``G`` in key G)
   * - ``off`` (default)
     - the chord name — ``G``
   * - ``replace``
     - the numeral instead of the chord — ``I``
   * - ``alongside``
     - the chord name **and** the numeral together — ``G (I)``

The ``alongside`` combination is **formattable** via ``doxtr_music_roman_format``
(global) or ``:roman-format:`` (per-song) — a template with ``{chord}`` and
``{roman}`` placeholders:

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - ``roman_format``
     - Renders (chord ``G``, numeral ``I``)
   * - ``{chord} ({roman})`` (default)
     - ``G (I)``
   * - ``{chord} {roman}``
     - ``G I``
   * - ``{roman}: {chord}``
     - ``I: G``
   * - ``{chord}\n{roman}``
     - ``G`` stacked over ``I``

Example::

   .. song::
      :roman-display: alongside
      :roman-format: {chord} ({roman})

      {key: G}
      [G]Amazing [C]grace

The numeral part is styled with the ``roman`` typography element (font / size /
color / background), independently of the chord — so you can render the chord in
one font and the numeral smaller, in another font/color (e.g. Solitreo).  The
template must contain both ``{chord}`` and ``{roman}`` and no other placeholder;
an invalid template warns and falls back to the default.  When a chord has no
numeral (unrecognized chord, or no ``{key}``), ``alongside`` degrades to the
chord name alone.  The legacy ``:roman-numerals:`` flag is equivalent to
``:roman-display: replace``.

.. _music-index-page-format:

Song-index page numbers
-----------------------

An alphabetical ``.. song-index::`` (``:style: index``) prints, in **LaTeX/PDF**,
a page number next to each song — a hyperlink pointing at the song's page (like
a book index).  ``doxtr_music_index_page_format`` controls how that page number
reads:

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - ``doxtr_music_index_page_format``
     - Renders (for a song on page 12)
   * - ``"{page}"`` (default)
     - ``12``
   * - ``"page {page}"``
     - ``page 12``
   * - ``"p. {page}"``
     - ``p. 12``

Example::

   doxtr_music_index_page_format = "page {page}"

The template must contain exactly one ``{page}`` placeholder and no other
placeholder; an invalid template warns and falls back to ``"{page}"``.  The
**entire** formatted phrase (not just the digits) is the hyperlink to the song's
page, so ``page 12`` links as one unit.  HTML and EPUB have no fixed pages, so
they show the linked song title only and this key has no effect there.

Style precedence
----------------

Resolved styles merge in four tiers, later winning per-attribute::

   core defaults  <  theme tier  <  doxtr_music_typography  <  per-song option

So the theme provides a baseline, your ``conf.py`` overrides it globally, and a
per-song ``:chord-color:`` overrides just that song.  A per-run singer color
(``{singer: X}`` + ``:singer-colors:``) wins on **color** only (font/size stay).

.. _music-dd-expressions:

``dd:`` color expressions (theme-derived colors)
------------------------------------------------

Any ``color`` / ``background`` value may be a **``dd:`` expression** instead of a
static color.  ``dd:`` expressions are resolved by ``doxtr-pdf-layout-core``
against its **semantic palette**, so colors track the active theme — switch to a
different color theme and every song re-colors automatically, with nothing
hardcoded.

.. list-table::
   :header-rows: 1
   :widths: 42 58

   * - Expression
     - Result
   * - ``dd:primary`` / ``dd:secondary`` / ``dd:success`` / …
     - The named palette color directly.
   * - ``dd:page``
     - The page background color.
   * - ``dd:primary:lighten:80``
     - 80% lighter (a tint) — useful for backgrounds.
   * - ``dd:primary:darken:30``
     - 30% darker.
   * - ``dd:secondary:contrast:fg:page``
     - The secondary color auto-adjusted for **WCAG contrast** against the page
       (so a light accent stays readable). ``:aa`` / ``:aaa`` / a numeric ratio
       may be appended to force a level.
   * - ``dd:#FFCC00:lighten:80``
     - An inline hex literal with an operation.

Example::

   doxtr_music_typography = {
       "title":  {"color": "dd:primary"},
       "chord":  {"color": "dd:secondary:contrast:fg:page"},  # WCAG-safe
       "section-verse-title": {"background": "dd:primary:lighten:85"},
   }

.. important::

   ``dd:`` expressions **require** ``doxtr-pdf-layout-core``.  If a ``dd:`` value
   is used and the theme is **not installed**, the build fails with an
   actionable error asking you to install the theme *or* use a static color
   (e.g. ``"#1a3d7a"`` or an xcolor name like ``"blue"``).  There is no silent
   fallback.  Static colors work with or without the theme.

.. _music-theme-integration:

Theme integration
-----------------

When ``doxtr-pdf-layout-core`` is the active theme (and
``doxtr_music_theme_interop`` is ``True``), its semantic palette + font are
mapped **conservatively** into the theme tier:

* the theme's body font/text color style the **lyrics**;
* the theme's ``secondary``/``info``/accent color styles the **chords**;
* the theme's ``primary``/heading color styles the **title**;
* a distinct panel/surface color tints the **section titles**.

Nothing is broadcast: a lone accent color never paints every element, and any
element you set in ``doxtr_music_typography`` wins over the theme.

Default lyric color
~~~~~~~~~~~~~~~~~~~

When the theme is active, lyrics with no explicit color use the **document's
body text color** — exactly the color the theme uses for ordinary body text — so
lyrics always match the surrounding prose.

Dark mode
~~~~~~~~~

When the document is built in **dark mode**, **every** doxtr-music color
transforms with the rest of the document using the theme's own helpers — the
song title, metadata rows, section titles/bodies, chords, lyrics, Roman
numerals, and multi-singer colors, whether set globally, per-song, or via
``:singer-colors:``:

* ``dd:`` expressions resolve against the theme's **dark** semantic palette, so
  ``dd:primary`` uses the dark-adjusted brand color;
* static hex colors (e.g. a hardcoded ``#b00020`` or a singer color) are
  **soft-inverted** for the dark page, the same transform the theme applies to
  body text and links;
* the default lyric color becomes the dark body text color.

No extra configuration is needed — the same ``conf.py`` produces correct light
and dark builds.
