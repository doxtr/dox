.. Doxtr Documentation master file

###################
Doxtr Documentation
###################

Welcome to **Doxtr** — an integrated documentation framework built on top of
`Sphinx <https://www.sphinx-doc.org/>`_.  Doxtr combines a unified multi-target
theming engine, visual diagram pipelines, task tracking, cross-linking,
sheet-music engraving, Hugo and AsciiDoc exporters, and containerised builds so
teams can author once in reStructuredText and publish crisp light/dark HTML,
PDF, EPUB, and Confluence output.

.. rubric:: Quick Start

Inside the ``doxtr/reactor`` container, build the HTML site and both light and
dark PDF themes from any Doxtr project:

.. code-block:: bash

   make clean && make html
   make latexpdf

See :doc:`guide/getting-started` for container setup, build targets, and the Aubergine
smart search language, :doc:`guide/theming` for the universal palette and renderer
architecture, and :doc:`guide/extending` to write custom brand themes or Sphinx
extensions.

.. toctree::
   :maxdepth: 5

   guide/guide
   basics/basics
   extensions/extensions
