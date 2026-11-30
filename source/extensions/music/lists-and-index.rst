Lists & index
=============

Two dynamic directives build song directories from the songs you have already
written, so a table of contents or a glossary stays in sync automatically as you
add, edit or remove songs.  Both render in HTML, LaTeX/PDF and EPUB from one
source, and both link back to the real song anchors in the document.

How songs are collected
-----------------------

Every ``.. song::``, ``.. chord-line::`` and ``.. song-include::`` registers its
metadata (its ``{title}``, ``{artist}``, ``{key}`` and any ``{meta:}`` keys —
see :doc:`getting-started`) in a project-wide registry.  ``.. song-list::`` and
``.. song-index::`` query that registry and emit cross-references to the matching
songs, wherever they live in the project.  You do **not** list songs by hand.

The directory is *incremental-build correct*: editing a song's metadata
re-resolves every list/index that could be affected; editing only a song's
lyrics (no metadata change) does not.

.. _music-song-list:

``.. song-list::``
------------------

Generate a filtered, cross-referenced bullet list of songs.  The optional
``:filter:`` selects which songs appear; ``:sort:`` orders them.

.. song-list::
   :filter: "rock" in tags and year > 1990
   :sort: title

**Options** (all optional):

.. list-table::
   :header-rows: 1
   :widths: 20 32 48

   * - Option
     - Values
     - Meaning
   * - ``:filter:``
     - a safe boolean expression, e.g. ``"rock" in tags and year > 1990``
     - Keep only the songs for which the expression is true (see
       :ref:`music-filter-expressions`).  Omit it to list **every** song.
   * - ``:sort:``
     - a metadata **key name**, e.g. ``title`` or ``year``
     - Stably sort the list by that metadata key (songs missing the key sort
       last).  Omit it to keep the project's deterministic registry order.

A ``:filter:`` that is valid but matches nothing renders an explicit empty-state
("No matching songs.") with no warning; a **malformed** ``:filter:`` renders the
same empty state **and** emits a build warning (it never falls back to listing
all songs).

.. _music-song-index:

``.. song-index::``
-------------------

Generate a glossary-style index: songs grouped under a heading per distinct
value of a metadata key.  ``:group-by:`` chooses the grouping key; ``:filter:``
and ``:sort:`` behave exactly as for ``.. song-list::``.

.. song-index::
   :group-by: artist
   :sort: title

**Options:**

.. list-table::
   :header-rows: 1
   :widths: 20 32 48

   * - Option
     - Values
     - Meaning
   * - ``:group-by:``
     - a metadata **key name**, e.g. ``artist`` or ``key``
     - Group songs by their value for that key.  This is a *key name*, not an
       expression.  Songs missing the key are collected under a single
       ``Other`` group, which always sorts last.
   * - ``:filter:``
     - a safe boolean expression
     - Restrict the indexed songs before grouping (see
       :ref:`music-filter-expressions`).
   * - ``:sort:``
     - a metadata **key name**
     - Order the songs *within* each group.
   * - ``:style:``
     - ``list`` (default) or ``index``
     - ``list`` groups by ``:group-by:`` into headings.  ``index`` renders a
       classic **alphabetical index**: songs grouped under a letter heading
       (A, B, C, …), each entry showing the song title and — in LaTeX/PDF — a
       hyperlinked **page number** pointing at the song (like a book index).

If you omit ``:group-by:``, every matching song is collected under the single
``Other`` group.

Alphabetical index (``:style: index``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

With ``:style: index`` the songs are laid out like a typical book index — a
letter heading followed by the song titles, each with a page number (in PDF)
hyperlinked to the song.  ``:group-by:`` is ignored (the grouping is by title
letter); ``:filter:`` still restricts which songs appear.

.. song-index::
   :style: index

The page number is formatted by the ``doxtr_music_index_page_format`` config key
(default ``"{page}"`` — the bare number; set ``"page {page}"`` to read
``page 12``).  The whole formatted phrase links to the song's page.  See
:ref:`music-index-page-format`.

.. _music-filter-expressions:

Filter expressions
-------------------

The ``:filter:`` option is evaluated by a **safe expression evaluator** — a
strict, allow-listed interpreter, never Python ``eval``.  Expressions come from
document authors and from included ``.cho`` metadata, so arbitrary code
execution is impossible: anything outside the allow-list is rejected as a
malformed filter (empty list + warning), never executed.

Each expression is evaluated once per song, against that song's metadata.  The
metadata keys are the names you can reference:

* Standard keys promoted from ChordPro directives: ``title``, ``subtitle``,
  ``artist``, ``album``, ``key``, ``tempo``, ``time``, ``capo`` — all strings.
* Custom keys from ``{meta:}``.  A single value is a string
  (``{meta: difficulty Beginner}`` → ``difficulty == "Beginner"``); a
  comma-separated value is a **list** (``{meta: tags rock, pop}`` →
  ``"rock" in tags``).

**Allowed in an expression:**

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Construct
     - Example
   * - Boolean operators ``and`` / ``or`` / ``not``
     - ``"rock" in tags and not "live" in tags``
   * - Comparisons ``==`` ``!=`` ``<`` ``<=`` ``>`` ``>=``
     - ``year >= 1990``
   * - Chained comparisons
     - ``1990 < year < 2000``
   * - Membership ``in`` / ``not in``
     - ``"rock" in tags`` (list) or ``"Am" in key`` (substring)
   * - String, number, boolean and ``None`` literals
     - ``artist == "The Nines"``
   * - List / tuple / set literals
     - ``key in ["C", "G", "D"]``

**Deliberately *not* allowed** (rejected as malformed): arithmetic (``year + 1``),
function calls, attribute access, subscripting/slicing, ternary ``if`` expressions,
comprehensions, lambdas and f-strings.  This keeps filters declarative and
side-effect-free.

Evaluation notes
~~~~~~~~~~~~~~~~~

* **Numeric strings coerce.**  Metadata values are stored as strings, so
  ``year > 1990`` compares ``"1995"`` numerically as expected.  If a value is not
  numeric, the ordering comparison fails safely to *false* (and emits a coercion
  note as a warning) rather than raising.
* **Unknown keys are falsy.**  Referencing a key a song does not have never
  raises: the song simply does not match.  ``not <missing>`` does **not** flip a
  missing key into a match.
* **``in`` is context-aware.**  On a list value it is list membership; on a
  string value it is a substring test.

Worked example
--------------

Given three songs:

.. code-block:: rst

   .. song::

      {title: Rocking Nineties}
      {artist: The Nines}
      {meta: tags rock, pop}
      {meta: year 1995}

      [C]Rocking in the [G]nineties

   .. song::

      {title: Old Ballad}
      {artist: The Nines}
      {meta: tags ballad}
      {meta: year 1975}

      [Am]An older [F]tune

   .. song::

      {title: Modern Rock}
      {artist: New Band}
      {meta: tags rock}
      {meta: year 2005}

      [D]Modern [A]rock song

A filtered list of rock songs released after 1990, sorted by title:

.. code-block:: rst

   .. song-list::
      :filter: "rock" in tags and year > 1990
      :sort: title

...matches *Modern Rock* and *Rocking Nineties* (not *Old Ballad*, which is a
ballad, nor any pre-1990 song).

An index grouped by artist:

.. code-block:: rst

   .. song-index::
      :group-by: artist

...produces a *New Band* group and a *The Nines* group; a song with no
``{artist}`` would appear under ``Other``.
