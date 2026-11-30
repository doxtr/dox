*****
Music
*****

The ``doxtr_music`` Sphinx extension renders **sheet music — chords over
lyrics** as first-class output in HTML, LaTeX/PDF and EPUB.  You write songs in
`ChordPro <https://www.chordpro.org/>`_ (or a legacy chords-over-lyrics block),
and every renderable feature ships all three output formats (or a documented,
tested fallback).

This chapter is both a **user guide** and a **reference**:

.. toctree::
   :maxdepth: 2

   getting-started
   directives
   lists-and-index
   roles
   configuration
   styling
   cli
   showcase

Quick example
=============

Add the extension to ``conf.py``::

   extensions = [
       # ...
       "doxtr_music",
   ]

Then write a song:

.. song::

   {title: Amazing Grace}
   {key: G}
   {start_of_verse}
   [G]Amazing [G7]grace how [C]sweet the [G]sound
   That [G]saved a [D]wretch like [G]me
   {end_of_verse}

Chords in ``[brackets]`` sit above the lyric word that follows; ``{directives}``
set metadata and open/close sections.  See :doc:`getting-started` for the full
syntax and :doc:`configuration` for every configuration key.
