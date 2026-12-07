XLinks, theme styling, interactivity, and exports
*************************************************

Automatic XLink resolution (``:xlink-columns:``)
================================================

Inline ``:xlink:`id``` roles inside any cell resolve automatically via RST
parsing.  When a spreadsheet or CSV column stores bare xlink IDs (such as
``sphinx-home`` or ``Custom Label <sphinx-home>``), list that column in
``:xlink-columns:`` to render real clickable links in HTML, EPUB, Confluence,
and LaTeX (honoring ``xlink_latex_show_urls``):

.. code-block:: rst

   .. smart-table:: Deliverables with Resolved XLinks
      :file: files/deliverables.csv
      :xlink-columns: Link
      :columns: Deliverable, Owner, Status, Link

.. smart-table:: Deliverables with Resolved XLinks
   :file: files/deliverables.csv
   :xlink-columns: Link
   :columns: Deliverable, Owner, Status, Link

Conditional theme-core tones (``:row-tone:`` & ``:cell-tone:``)
===============================================================

Highlight rows or individual cells using ``doxtr-theme-core`` semantic tones
(``primary``, ``secondary``, ``info``, ``success``, ``warning``, ``danger``).
Colours adapt automatically between light mode and dark mode in both HTML and
LuaLaTeX PDF builds:

.. code-block:: rst

   .. smart-table:: Conditional Row & Cell Tones
      :file: files/deliverables.csv
      :row-tone: danger if Status == "Blocked", success if Status == "Done"
      :cell-tone: Hours:warning if val("Hours") >= 30
      :columns: Deliverable, Owner, Status, Hours

.. smart-table:: Conditional Row & Cell Tones
   :file: files/deliverables.csv
   :row-tone: danger if Status == "Blocked", success if Status == "Done"
   :cell-tone: Hours:warning if val("Hours") >= 30
   :columns: Deliverable, Owner, Status, Hours

Client-side HTML interactivity & downloadable exports
=====================================================

In HTML builds, ``:interactive:`` (``true`` | ``false`` | ``sort`` | ``filter``)
enables zero-dependency column header sorting (keeping summary rows pinned at
the bottom) and live text filtering (supporting ``!term`` negation).

Use ``:export:`` (``csv``, ``xlsx``, ``ods``, ``all``, ``none``) and
``:export-filename:`` to generate downloadable files from the **filtered and
computed** table:

.. code-block:: rst

   .. smart-table:: Interactive Deliverable Explorer with Exports
      :file: files/deliverables.csv
      :compute: Cost=val("Hours") * val("Rate")
      :columns: Deliverable, Owner, Status, Hours, Cost, Link
      :xlink-columns: Link
      :total-columns: Hours, Cost
      :interactive: true
      :export: csv, xlsx, ods
      :export-filename: doxtr-deliverables

.. smart-table:: Interactive Deliverable Explorer with Exports
   :file: files/deliverables.csv
   :compute: Cost=val("Hours") * val("Rate")
   :columns: Deliverable, Owner, Status, Hours, Cost, Link
   :xlink-columns: Link
   :total-columns: Hours, Cost
   :interactive: true
   :export: csv, xlsx, ods
   :export-filename: doxtr-deliverables

Output format notes
===================

- **HTML**: Interactive container with toolbar, responsive horizontal scroll,
  theme-core ``--dd-*`` tokens (light & dark), and export download buttons.
- **LaTeX / PDF**: Emits bare ``nodes.table`` so ``doxtr-pdf-layout-core``'s
  overflow protection, column sizing, ``longtable`` promotion, and
  auto-landscape apply seamlessly, alongside light/dark-aware summary & tone
  shading.
- **EPUB**: Clean static tables without JavaScript controls.
- **Confluence**: Clean Storage Format tables, downgraded links without HTML
  icon spans, and export files attached as native page attachments.
- **OpenDocument**: Standard docutils CALS ``nodes.table`` compatible with
  ``docutils.writers.odf_odt``, plus styled ``.ods`` spreadsheet exports.
