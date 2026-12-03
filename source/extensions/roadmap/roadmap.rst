*******
Roadmap
*******

The ``doxtr_roadmap`` extension provides a ``.. roadmap::`` directive that
generates PlantUML Gantt roadmaps directly from CSV, TSV, Excel
(:file:`.xlsx` / :file:`.xlsm`), OpenDocument (:file:`.ods` / :file:`.fods`),
reStructuredText table, or remote CSV/TSV URL data sources powered by
:doc:`../data-core/data-core`.  Rows are passed through optional tag, query, and
period filters and emitted as a PlantUML Gantt chart rendered by
:xlink:`sphinxcontrib.plantuml <plantuml-home>`.  The extension integrates with
``doxtr-xlink`` for clickable task links and with ``doxtr-theme-core`` palettes
for consistent light and dark rendering across HTML, EPUB3, and LuaLaTeX PDF.

PlantUML :xlink:`v1.2026.7 or newer <plantuml-home>` is required.  The
extension checks the installed version at build startup and aborts the build (or
warns, depending on configuration) if the requirement is not met.

.. toctree::
   :maxdepth: 2
   :hidden:

   getting-started
   csv-files
   structure
   views
   figures
   links
   filtering
   styling
   colored-roadmap
   doxtr-roadmap
   reference
