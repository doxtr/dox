Showcase
========

This page renders live examples with a **custom styling configuration** so you
can see the extension's capabilities.  The ``conf.py`` for this build registers
named fonts per element and takes colors from the active
``doxtr-pdf-layout-core`` semantic palette using ``dd:`` expressions — so
switching to a different color theme re-colors every song automatically, with no
hardcoded values:

.. code-block:: python

   doxtr_music_typography = {
       # Named fonts (installed on the build host).
       # Lyrics: font only — color left unset so lyrics use the theme's document
       # body text color (black in light, the dark text color in dark mode).
       "lyrics":   {"font": "Lato"},
       "chord":    {"font": "Anton",        "color": "dd:secondary:contrast:fg:page"},
       "title":    {"font": "Kavoon",       "color": "dd:primary"},
       "metadata": {"font": "SirinStencil", "color": "dd:primary"},
       "section-title": {"font": "Dekko",   "color": "dd:primary"},
       "roman":    {"font": "Solitreo",    "color": "dd:secondary:contrast:fg:page"},
       # Backgrounds derived from the palette too (lightened tints).
       "section-verse-title":    {"background": "dd:primary:lighten:85"},
       "section-chorus-title":   {"background": "dd:success:lighten:80"},
       "section-body":           {"size": "0.98em"},
       "section-highlight-body": {"background": "dd:warning:lighten:70"},
   }

The ``dd:`` expressions are resolved by ``doxtr-pdf-layout-core`` against its
semantic palette.  ``dd:secondary:contrast:fg:page`` derives a **WCAG-safe**
chord color from the (light) ``secondary`` accent so it stays readable on the
page background — no manual contrast tuning.  Using a ``dd:`` value without the
theme installed raises an actionable error (install the theme, or use a static
color).

Song directive
--------------

A basic song.  The title uses **Kavoon**, chords **Anton**, lyrics **Lato**, the
section label **Dekko**, and the metadata **SirinStencil**; the colors are the
theme's semantic palette (title = primary, chords = secondary).

.. song::

   {title: Amazing Grace}
   {key: G}
   {start_of_verse}
   [G]Amazing [G7]grace how [C]sweet the [G]sound
   That [G]saved a [D]wretch like [G]me
   {end_of_verse}

Transposition
-------------

The **same** Amazing Grace at ``:transpose: 2`` — compare with the example
above: ``G→A``, ``G7→A7``, ``C→D``, ``D→E``.  The stored source is untouched.

.. song::
   :transpose: 2

   {title: Amazing Grace (transposed +2)}
   {key: G}
   {start_of_verse}
   [G]Amazing [G7]grace how [C]sweet the [G]sound
   That [G]saved a [D]wretch like [G]me
   {end_of_verse}

Multi-singer duet
-----------------

Distinct per-singer colors via ``{singer: X}`` and ``:singer-colors:``.
Singer colors accept static hex, xcolor names, or ``dd:`` expressions, and are
dark-mode adapted like every other color (here the two static colors soft-invert
for a dark build).

.. song::
   :singer-colors: A: #1a6e1a, B: #1a3d7a

   {title: Duet}
   {start_of_verse}
   {singer: A}
   [C]Hello [Am]world
   {singer: B}
   [F]Goodbye [G]now
   {end_of_verse}

Typography overrides + highlight
--------------------------------

Per-song inline overrides, plus a ``highlight`` section whose yellow body
background marks the lyrics ``Line here two`` (a marker-pen effect).

.. song::
   :chord-color: #b00020
   :lyrics-size: large
   :title-color: #1a3d7a

   {title: Styled Song}
   {key: D}
   {tempo: 96 BPM}
   {start_of_verse}
   [C]Hello [Am]world
   {end_of_verse}
   {start_of_highlight}
   [F]Line [G]here two
   {end_of_highlight}

Section and metadata styling
----------------------------

Per-kind section titles (verse tinted, chorus green) and a per-key metadata row
(``Tempo`` in the stencil font).

.. song::

   {title: A Little Song}
   {key: G}
   {tempo: 120 BPM}
   {start_of_verse}
   [G]Verse [C]line one
   [D]Verse [G]line two
   {end_of_verse}
   {start_of_chorus}
   [C]Chorus [G]here
   [D]Sing [G]out
   {end_of_chorus}
   {start_of_bridge}
   [Em]A [C]quiet [D]bridge
   {end_of_bridge}

Chord-line directive
--------------------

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

Song include
------------

.. song-include:: files/amazing.cho

Public-domain songs from files
------------------------------

These songs are stored as external files under ``files/`` and rendered from
disk — two ChordPro ``.cho`` files, a MusicXML score, and an ABC tune — all
converging on the same chords-over-lyrics layout.

*Scarborough Fair* and *Greensleeves* are traditional English ballads in
ChordPro:

.. song-include:: files/scarborough-fair.cho

.. song-include:: files/greensleeves.cho

*Swing Low, Sweet Chariot* is imported from a **MusicXML** score — the chord
symbols (``<harmony>``) and lyrics (``<lyric>``) are converted to the same token
model, so it renders exactly like a ``.. song::`` and inherits transposition,
Roman analysis and typography:

.. import-musicxml:: files/swing-low.musicxml

*When the Saints Go Marching In* is imported from an **ABC** tune, where the
``"C"`` inline chord symbols and the ``w:`` lyric line become chords over
lyrics:

.. import-abc:: files/when-the-saints.abc

Alphabetical index of every song
--------------------------------

An alphabetical ``.. song-index:: :style: index`` of all the songs in this
chapter.  In the PDF each entry shows a page number — formatted by
``doxtr_music_index_page_format`` (this build uses ``"page {page}"``) — and the
whole ``page N`` phrase is a hyperlink to the song.

.. song-index::
   :style: index

Inline roles
------------

Running prose can mention a :chord:`Am7` chord, a :key:`G` key, or a Roman
numeral :roman:`IV` without leaving the paragraph.

Chord progression
-----------------

.. chord-progression::
   :key: C

   C | Am | F | G
   Dm | G7 | C | C

Full-length song (multi-page)
-----------------------------

A complete public-domain song — *The Battle Hymn of the Republic* (words by
Julia Ward Howe, 1861; traditional tune) — with every verse and a repeated
chorus.  It is long enough to span several pages, exercising page breaks, the
``\needspace`` guard and repeated section styling across page boundaries.  It
enables ``:roman-display: alongside`` so each chord shows its name **and** its
functional Roman numeral (in the key of G: ``G (I)``, ``C (IV)``, ``D (V)``);
the numeral is rendered in the Solitreo Roman font (styled independently of the
chord via the ``roman`` typography element).  The alongside format is
controlled by ``:roman-format:`` (here ``{chord} ({roman})``).

.. song::
   :roman-display: alongside
   :roman-format: {chord} ({roman})

   {title: The Battle Hymn of the Republic}
   {key: G}
   {tempo: 100 BPM}

   {start_of_verse}
   Mine [G]eyes have seen the [C]glory of the [G]coming of the [D]Lord
   He is [G]trampling out the [C]vintage where the [G]grapes of wrath are [D]stored
   He hath [G]loosed the fateful [C]lightning of His [G]terrible swift [D]sword
   His [G]truth is [D]marching [G]on
   {end_of_verse}

   {start_of_chorus}
   [G]Glory, glory, halle[C]lujah
   [G]Glory, glory, halle[D]lujah
   [G]Glory, glory, halle[C]lujah
   His [G]truth is [D]marching [G]on
   {end_of_chorus}

   {start_of_verse}
   I have [G]seen Him in the [C]watch-fires of a [G]hundred circling [D]camps
   They have [G]builded Him an [C]altar in the [G]evening dews and [D]damps
   I can [G]read His righteous [C]sentence by the [G]dim and flaring [D]lamps
   His [G]day is [D]marching [G]on
   {end_of_verse}

   {start_of_chorus}
   [G]Glory, glory, halle[C]lujah
   [G]Glory, glory, halle[D]lujah
   [G]Glory, glory, halle[C]lujah
   His [G]day is [D]marching [G]on
   {end_of_chorus}

   {start_of_verse}
   I have [G]read a fiery [C]gospel writ in [G]burnished rows of [D]steel
   As ye [G]deal with my con[C]temners so with [G]you my grace shall [D]deal
   Let the [G]Hero born of [C]woman crush the [G]serpent with His [D]heel
   Since [G]God is [D]marching [G]on
   {end_of_verse}

   {start_of_chorus}
   [G]Glory, glory, halle[C]lujah
   [G]Glory, glory, halle[D]lujah
   [G]Glory, glory, halle[C]lujah
   Since [G]God is [D]marching [G]on
   {end_of_chorus}

   {start_of_verse}
   He has [G]sounded forth the [C]trumpet that shall [G]never call re[D]treat
   He is [G]sifting out the [C]hearts of men be[G]fore His judgment [D]seat
   Oh be [G]swift my soul to [C]answer Him be [G]jubilant my [D]feet
   Our [G]God is [D]marching [G]on
   {end_of_verse}

   {start_of_chorus}
   [G]Glory, glory, halle[C]lujah
   [G]Glory, glory, halle[D]lujah
   [G]Glory, glory, halle[C]lujah
   Our [G]God is [D]marching [G]on
   {end_of_chorus}

   {start_of_verse}
   In the [G]beauty of the [C]lilies Christ was [G]born across the [D]sea
   With a [G]glory in His [C]bosom that trans[G]figures you and [D]me
   As He [G]died to make men [C]holy let us [G]die to make men [D]free
   While [G]God is [D]marching [G]on
   {end_of_verse}

   {start_of_chorus}
   [G]Glory, glory, halle[C]lujah
   [G]Glory, glory, halle[D]lujah
   [G]Glory, glory, halle[C]lujah
   While [G]God is [D]marching [G]on
   {end_of_chorus}
