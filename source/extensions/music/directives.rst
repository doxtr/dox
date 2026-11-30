Directives
==========

Every directive renders in HTML, LaTeX/PDF and EPUB from one source.

.. _music-song:

``.. song::``
-------------

Render an inline `ChordPro`_ song.  The body is the song source; directive
options (see below) apply to this one song.

.. song::

   {title: Song Directive}
   {key: C}
   {start_of_verse}
   [C]Hello [Am]world
   {end_of_verse}

**Options** (all optional):

.. list-table::
   :header-rows: 1
   :widths: 28 20 52

   * - Option
     - Values
     - Meaning
   * - ``:transpose:``
     - integer (semitones, e.g. ``2`` or ``-3``)
     - Shift every chord for display; the stored source is untouched.  Mutually
       exclusive intent with ``:key:`` (``:transpose:`` wins, with a warning).
   * - ``:key:``
     - a key name (``G``, ``Bb``, ``Am``, …)
     - Transpose the song to this target key (chosen enharmonic spelling).
   * - ``:roman-display:``
     - ``off`` / ``replace`` / ``alongside``
     - Show the chord name, the Roman numeral instead, or both together (see
       :ref:`the configuration reference <music-roman-display>`).
   * - ``:roman-format:``
     - a ``{chord}`` / ``{roman}`` template, e.g. ``{chord} ({roman})``
     - The ``alongside`` combination format (per-song override).
   * - ``:roman-numerals:``
     - flag (no value)
     - Legacy alias for ``:roman-display: replace`` (numeral instead of chord).
   * - ``:singer-colors:``
     - ``A: #1a6e1a, B: #1a3d7a`` (comma-separated ``id: color`` pairs)
     - Per-song singer→color map (overrides the global config for this song).
   * - ``:<element>-<prop>:``
     - a style value
     - Per-song typography override, e.g. ``:chord-color:``, ``:lyrics-size:``,
       ``:title-background:``.  See :doc:`styling` for elements and properties.

Transposition is verifiable — the same song at ``:transpose: 2`` shifts
``G→A``, ``C→D``, ``D→E``:

.. song::
   :transpose: 2

   {title: Song Directive (transposed +2)}
   {key: C}
   {start_of_verse}
   [C]Hello [Am]world
   {end_of_verse}

.. _music-chord-line:

``.. chord-line::``
-------------------

A legacy Ultimate-Guitar-style block: a chord row sits directly above its lyric
row, and chords anchor to lyric characters strictly **by column**.  A bracketed
``[Chorus]`` line on its own is a section header, not a chord.  Accepts the same
options as ``.. song::``.

.. chord-line::

   {title: Legacy Song}
   Verse 1
   Am      C
   Hello world here
   G          F
   Line follows two
   [Chorus]
   C        G
   Sing out it loud

.. _music-song-include:

``.. song-include::``
---------------------

Render an external ChordPro ``.cho`` file exactly like ``.. song::``.  The path
is resolved relative to the document and confined to the source tree.

::

   .. song-include:: files/amazing.cho

.. song-include:: files/amazing.cho

.. _music-chord-progression:

``.. chord-progression::``
--------------------------

Lay chords out in a grid (a table).  ``:key:`` enables Roman-numeral analysis.

.. chord-progression::
   :key: C

   C | Am | F | G
   Dm | G7 | C | C

.. _music-imports:

``.. import-musicxml::`` / ``.. import-abc::``
----------------------------------------------

Import an external **MusicXML** (``.musicxml`` / ``.xml``) or **ABC** (``.abc``)
file and render its chord + lyric layer like a song.  Both converge on the same
token model, so an imported song inherits transposition, Roman analysis,
typography and the rest.

::

   .. import-musicxml:: files/swing-low.musicxml
   .. import-abc:: files/when-the-saints.abc

A MusicXML score (*Swing Low, Sweet Chariot*, a public-domain spiritual) — its
``<harmony>`` chord symbols and ``<lyric>`` syllables become chords over lyrics:

.. import-musicxml:: files/swing-low.musicxml

An ABC tune (*When the Saints Go Marching In*) — the inline ``"C"`` chord
symbols anchor over the ``w:`` lyric line:

.. import-abc:: files/when-the-saints.abc

MusicXML import needs the optional ``defusedxml`` dependency
(``pip install doxtr-music[musicxml]``) for safe parsing of untrusted files.

.. _ChordPro: https://www.chordpro.org/
