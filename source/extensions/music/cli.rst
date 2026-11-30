CLI: ``doxtr-music-convert``
============================

The extension ships a standalone command-line tool that converts monospaced
**chords-over-lyrics** text (Ultimate-Guitar style) into inline `ChordPro`_
suitable for pasting into a ``.. song::`` directive.  It imports **without
Sphinx** (the parser layer is standalone).

Usage
-----

.. code-block:: bash

   doxtr-music-convert input.txt          # convert a file -> ChordPro on stdout
   doxtr-music-convert --stdin < in.txt    # read standard input
   doxtr-music-convert --clipboard         # read the system clipboard
   doxtr-music-convert input.txt -o out.cho  # write to a file
   doxtr-music-convert --version

Options
-------

.. list-table::
   :header-rows: 1
   :widths: 26 74

   * - Option
     - Meaning
   * - ``<file>`` (positional)
     - Read the chords-over-lyrics text from this file (UTF-8).
   * - ``--stdin``
     - Read from standard input (also the default when no file is given).
   * - ``--clipboard``
     - Read from the system clipboard.  Requires an optional clipboard backend
       (``pip install doxtr-music[clipboard]``); a clear error + non-zero exit
       if it is unavailable.
   * - ``-o`` / ``--output <file>``
     - Write the ChordPro to a file instead of stdout (UTF-8).
   * - ``--version``
     - Print the installed version.

The input sources (``<file>`` / ``--stdin`` / ``--clipboard``) are mutually
exclusive.  Conversion warnings (ragged columns, tabs, …) are written to stderr.

Example
-------

Input (``in.txt``)::

   G          C        G
   Amazing grace how sweet the sound

Command::

   doxtr-music-convert in.txt

Output::

   [G]Amazing grace how [C]sweet the [G]sound

.. _ChordPro: https://www.chordpro.org/
