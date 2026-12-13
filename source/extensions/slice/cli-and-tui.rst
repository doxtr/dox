.. _slice-cli-and-tui:

CLI, Textual TUI & doxtr-cli Integration
****************************************

``doxtr-slice`` exposes two equivalent CLI executables—``doxtr-slice`` and the
short alias ``slice``—plus direct ``--slice`` integration in ``doxtr-cli``
(``0.4.0+``).

CLI Subcommands
===============

.. code-block:: bash

   doxtr-slice --version
   doxtr-slice --help

.. list-table:: ``doxtr-slice`` Subcommands
   :header-rows: 1
   :widths: 22 78

   * - Command
     - Description
   * - ``doxtr-slice tree``
     - Parse RST/MyST files cleanly (skipping code blocks) and print the
       Knowledge Base document/section/asset hierarchy.
   * - ``doxtr-slice init NAME``
     - Scaffold a new slice TOML profile under ``slices/NAME.toml``.
   * - ``doxtr-slice list``
     - List saved slice profiles discovered in the project.
   * - ``doxtr-slice inspect PROFILE``
     - Resolve kept documents, partial sections, ancestor docs, collected assets,
       and unresolved outgoing references without building.
   * - ``doxtr-slice build PROFILE``
     - Compile a slice into HTML, SingleHTML, light/dark PDF, EPUB3, or any
       other Sphinx builder (with optional ``--verify`` and ``--zip``).
   * - ``doxtr-slice export PROFILE --out DIR``
     - Export a slice into a standalone, editable Sphinx source project.
   * - ``doxtr-slice tui [PROFILE]``
     - Launch the interactive three-pane Textual TUI to browse, curate, audit,
       save, build, or export slices.

Common CLI Examples & Options
-----------------------------

.. code-block:: bash

   # Explore tree & find section slugs matching "d2"
   doxtr-slice tree --depth 4 --search d2 --json

   # Create a new custom profile
   doxtr-slice init mpls-primer --structure custom --title "MPLS Primer" \
     --include networking/routing/intro-mpls

   # Audit kept docs, assets, and unresolved links as JSON
   doxtr-slice inspect diagrams-primer --json

   # Build HTML + PDF + EPUB + distributable archive directly via doxtr-slice
   doxtr-slice build diagrams-primer --format html --format pdf-light --zip

   # Export standalone editable Sphinx sources (skip Sphinx dependency pass if needed)
   doxtr-slice export diagrams-primer --out ./dist/diagrams-primer --overwrite

.. list-table:: Key CLI Flags by Subcommand
   :header-rows: 1
   :widths: 24 28 48

   * - Subcommand
     - Flag
     - Purpose
   * - ``tree``
     - ``--depth``, ``--search``, ``--json``
     - Limit display depth, filter nodes by title/doc/path, or emit JSON.
   * - ``init``
     - ``--title``, ``--structure``, ``--include``, ``--out``, ``--force``
     - Set slice metadata, repeat ``--include`` rules, or overwrite existing TOML.
   * - ``list``
     - ``--slices-dir``, ``--json``
     - Override slice directory (default ``slices``) or output JSON metadata.
   * - ``inspect``
     - ``--project-dir``, ``--source-dir``, ``--json``
     - Audit plan & unresolved references as table or JSON report.
   * - ``build``
     - ``--format``, ``--builder``, ``--output-dir``, ``--clean``, ``--verify``, ``--zip``
     - Target ``html``, ``singlehtml``, ``pdf``, ``pdf-light``, ``pdf-dark``,
       ``epub``, ``all``, or custom builders; verify & archive as ``<name>.zip``.
   * - ``export``
     - ``--out`` (required), ``--overwrite``, ``--no-sphinx-deps``
     - Write trimmed sources + assets; optionally disable the Sphinx ``dummy``
       dependency pass and use static scanning only.

``doxtr-cli`` Integration (``--slice``)
=======================================

When ``doxtr-cli>=0.4.0`` is installed, pass ``--slice <profile|path>`` directly
to ``doxtr build``, ``doxtr clean``, and ``doxtr serve``:

.. code-block:: bash

   # Build isolated HTML, light/dark PDF, auto/light/dark EPUB, bundle downloads, and verify
   doxtr build --slice diagrams-primer --clean --verify

   # Preview only the HTML target for the slice
   doxtr build --slice diagrams-primer html

   # Serve only the sliced HTML build locally with live rebuild watch
   doxtr serve --slice diagrams-primer --watch --port 8008

   # Clean only build/slices/diagrams-primer/ without deleting the main build
   doxtr clean --slice diagrams-primer

Under the hood, ``resolve_slice_context()`` redirects ``build_root`` to
``build/<build_subdir>/<slice_name>/``, injects the temporary ``-c`` confdir
shim when ``doxtr_slice`` is not in ``conf.py``, overrides output/PDF/EPUB
filenames to match ``output.latex_name`` (or ``slice.name``), and narrows
``[verify].required_html_pages`` to ``["index.html"]``.

Interactive Textual TUI (``doxtr-slice tui``)
=============================================

Launch the terminal UI with or without an existing profile:

.. code-block:: bash

   doxtr-slice tui
   doxtr-slice tui slices/diagrams-primer.toml

The screen is arranged into three synchronized panes:

1. **Knowledge Base Tree (left)**: Shows tri-state selection markers
   (unchecked, checked, or partial), ``intro`` indicators on documents,
   and asset counts.
2. **Outline Pane (top right)**: Shows ``preserve`` or ``custom`` ordering,
   virtual groups, and document/section slices in build order.
3. **Inspector Pane (bottom right)**: Runs live link auditing and previews kept
   docs, asset counts, and outgoing unresolved references.

.. list-table:: TUI Keybindings
   :header-rows: 1
   :widths: 18 82

   * - Key
     - Action
   * - ``Space``
     - Toggle tri-state selection on the focused Part, document, or subsection.
   * - ``i``
     - Toggle ``include_intro`` on the selected document.
   * - ``/``
     - Focus the search/filter bar to jump cleanly across docs and headings.
   * - ``m``
     - Switch between ``preserve`` and ``custom`` hierarchy modes.
   * - ``J`` / ``K``
     - Move the selected item down or up in the custom outline.
   * - ``g``
     - Create or assign a virtual ``[[group]]`` Part/Chapter in custom mode.
   * - ``d``
     - Drop an item from the outline.
   * - ``a``
     - Add an unresolved outgoing reference target directly into the slice.
   * - ``M``
     - Edit slice metadata (name, title, subtitle, author, version, preface, link
       policy) in a modal dialog.
   * - ``s`` / ``Ctrl+S``
     - Save the profile cleanly to TOML.
   * - ``b``
     - Build HTML/PDF/EPUB or export standalone Sphinx sources from inside the TUI.
   * - ``j`` / ``k`` / ``q``
     - Navigate down/up through the tree or quit the TUI.
