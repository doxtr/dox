.. _xlink-browser-use-cases:

**************************************
Use Cases & Workflow Configuration
**************************************

Personal Manual Bookmark Collections
====================================

Use **Manual File Mode** when you want deterministic filing into named
``.xlink`` files while browsing:

1. In **Settings -> 2. Files & Section Names**, create files with friendly
   display names — for example **My Recipes** backed by ``recipes.xlink`` or
   **Laws & Compliance** backed by ``legal/laws.xlink``.
2. Optionally create nested folders whose names and descriptions live in
   ``.xlink/section-name.rsti`` and ``.xlink/section-description.rsti``.
3. In **Settings -> 3. Filing & Bookmarks Sync**, set **Default Popup Filing
   Mode** to **Manual File Selection (.xlink)**.
4. Click the extension icon (``Alt+Shift+S``), check the duplicate indicator,
   pick **My Recipes (recipes.xlink)**, add tags, and save.

Git-Managed Sphinx Documentation
================================

Use this workflow when your team stores project links in ``docs/source/xlinks/``:

1. Select your repository's ``source/xlinks`` folder under **1. Workspace &
   Setup**.
2. Open **4. Taxonomy & AI Classifier**, enter ``../conf.py``, and click
   **Import Sphinx conf.py Tags** to safely parse ``xlink_allowed_tags`` and
   ``xlink_allowed_tag_patterns`` via Python's read-only AST (``conf.py`` is
   never executed).
3. Press ``Alt+Shift+X`` to open the **Search & AI Review Dashboard**, locate
   any link, and press ``Shift+Enter`` to copy ``:xlink:`link-id``` directly
   for reStructuredText documents.

Mixed Mode & AI Auto-Classification
===================================

When capturing links quickly without deciding the final category upfront:

1. Click **Initialize from Existing Files** in **4. Taxonomy & AI Classifier**
   to generate ``xlink-taxonomy.yaml`` from your current ``.xlink`` files and
   section headers.
2. Switch the popup to **AI Queue (to-classify.txt)** (or set **Remember Last
   Used**). Saved bookmarks are written as valid ``.xlink`` lines alongside
   ``# page-description:``, ``# selected-text:``, and ``# user-note:`` context
   comments in ``to-classify.txt``.
3. Choose an AI classifier strategy in **Settings -> 4. Taxonomy & AI Classifier**:

   - **External Only**: Let an external AI agent (for example ``pi`` or a custom
     script) read ``to-classify.txt`` and ``xlink-taxonomy.yaml`` directly.
   - **External CLI Agent**: Configure ``pi``, ``claude``, ``codex``, or a
     custom command template (supports ``{prompt_file}``, ``{workspace_dir}``).
   - **OpenAI-Compatible API / Ollama / Anthropic**: Configure an endpoint such
     as ``http://localhost:11434/v1`` (Ollama) or ``https://api.openai.com/v1``
     with ``env:OPENAI_API_KEY`` (secrets stay solely in local host config).
4. Open the **AI Classification Queue** tab in the dashboard (``Alt+Shift+X``),
   click **Classify with AI (Preview)**, inspect or adjust proposed files, IDs,
   and tags, and click **Apply Selected**. You can also run this from the CLI:

   .. code-block:: bash

      doxtr-xlink-host classify --dry-run
      doxtr-xlink-host classify --apply

Two-Way Bookmarks Bar Sync
==========================

With **Bookmarks Bar Sync** enabled (default), the extension maintains a
dedicated ``XLinks`` folder on your Bookmarks Bar (never touching personal
bookmarks outside ``XLinks``):

- Folder and file sections mirror ``.xlink/section-name.rsti`` and
  ``# xlink-section-name:``.
- Adding, renaming, editing, or dragging bookmarks inside ``XLinks`` updates the
  backing ``.xlink`` files losslessly while preserving IDs and ``bib:*`` tags.
- Enabling the optional ``To Classify`` inbox bookmark folder syncs links
  dropped into it straight into ``to-classify.txt``; dragging them out into a
  file folder moves them into that ``.xlink`` file.
- Deleting an entire synced folder defaults to **Safe Trash**, moving the
  backing file or directory into ``.xlink-trash/<timestamp>_<name>`` instead of
  permanently deleting it.

URL-Bar Omnibox Search (``xl``)
===============================

Type ``xl`` followed by a space or ``Tab`` in your browser address bar to
search every ``.xlink`` entry using the same operators as ``.. xlink-search::``
plus ``file:`` filtering:

.. code-block:: text

   xl sourdough
   xl tag:legal -tag:internal
   xl inurl:github.com file:recipes
   xl !file:archive

Press ``Enter`` to navigate directly or choose the bottom suggestion to launch
the full Search Dashboard with your query pre-filled.
