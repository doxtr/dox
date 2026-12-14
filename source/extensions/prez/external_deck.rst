.. slide:: External Deck & Handout Profile
   :layout: title
   :background-color: dd:secondary

   .. slide-text:: Authored Once in an External ``:file:``
      :effects: glow
      :size: xl
      :align: center

   This deck demonstrates ``.. deck::`` with ``:file: external_deck.rst``,
   ``:aspect-ratio: 16:10``, ``:color-scheme: dark``, ``:pdf-mode: handout``,
   ``:pdf-columns: 2``, and ``:confluence-style: panels``.

   .. notes::

      Speaker notes appear in Beamer handout mode, Reveal speaker view (press S),
      EPUB cards, and collapsible Confluence expand macros.

.. slide:: Print Handout & Confluence Panels
   :layout: two-column
   :transition: fade

   .. slide-columns::
      :widths: 1 1
      :align: top

      .. slide-column::

         .. slide-box:: PDF Handout Layout
            :tone: primary

            In LaTeX PDF output, ``:pdf-mode: handout`` arranges 2 slides per
            row (``:pdf-columns: 2``) and forces presenter notes below each card.

      .. slide-column::

         .. slide-box:: Confluence Panel Mode
            :tone: info

            Setting ``:confluence-style: panels`` wraps each flattened slide in a
            structured Confluence ``panel`` macro while preserving speaker notes.

   .. notes::

      Second slide note rendered under column 2 in 2-column Beamer handout output.
