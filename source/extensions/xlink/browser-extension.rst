.. _xlink-browser-extension:

*****************************
Doxtr XLink Browser Extension
*****************************

The **Doxtr XLink Browser Extension** brings ``doxtr-xlink`` bookmark authoring
directly into your daily web browser across **Chrome, Brave, Edge, Vivaldi,
Chromium, Arc, and Firefox** on **macOS, Linux, and Windows**.

Instead of scattering links across isolated browser profiles, every saved page
or right-clicked link lands directly inside plain-text ``.xlink`` files (or an
AI classification queue) in any folder you pick on your local filesystem — such
as a Git-managed Sphinx ``docs/source/xlinks/`` repository.

.. d2:: browser_extension_architecture.d2
   :caption: End-to-end architecture connecting the MV3 browser extension, the local Native Messaging companion (doxtr-xlink-host), and your .xlink files on disk.

What the Extension Does
=======================

.. list-table:: Browser Extension Capabilities
   :header-rows: 1
   :widths: 26 74

   * - Capability
     - Description
   * - Mixed Filing Mode
     - Choose per bookmark between **Manual File Mode** (select a specific
       ``.xlink`` file displayed by its friendly ``# xlink-section-name:``,
       such as **My Recipes** backed by ``recipes.xlink``) and **AI
       Auto-Classification Mode** (append to ``to-classify.txt`` with page
       descriptions, text selections, and hints).
   * - User-Chosen Storage Folder
     - Pick any local or Git-managed directory using a native OS folder picker.
   * - Section & Folder Naming
     - Create new ``.xlink`` files and subfolders and customize
       ``# xlink-section-name:``, ``# xlink-section-description:``, and
       ``.xlink/*.rsti`` folder metadata directly in Extension Settings.
   * - Pluggable AI Classification
     - Define your categories and allowed tags in ``xlink-taxonomy.yaml`` (or
       import ``xlink_allowed_tags`` safely from a Sphinx ``conf.py``), then
       run **Classify with AI (Preview)** using external CLI agents (``pi``,
       ``claude``, ``codex``, custom) or direct LLM APIs (OpenAI-compatible,
       Ollama, Anthropic) and apply selectively after review.
   * - Two-Way Bookmarks Bar Sync
     - Mirrors your ``.xlink`` folders and files into a dedicated ``XLinks``
       folder on the browser's Bookmarks Bar (plus optional ``To Classify``
       inbox folder). Additions, edits, moves, and folder renames in the
       browser stay synchronized with disk, with Safe Trash protection against
       accidental folder deletion.
   * - URL-Bar Omnibox Search (``xl``)
     - Type ``xl <query>`` in the browser address bar to search all ``.xlink``
       bookmarks using ``tag:``, ``-tag:``, ``!tag:``, ``inurl:``, ``-inurl:``,
       and ``file:`` filters.

.. note::

   **Why a local companion is required**: Firefox does not expose the Web File
   System Access API for local directories, and Chromium browsers drop
   directory permissions on restart. The lightweight ``doxtr-xlink-host``
   companion communicates over standard browser **Native Messaging** (stdio
   JSON) without opening network ports or requiring any cloud account.

   **Apple Safari** does not implement the WebExtensions ``bookmarks`` or
   ``omnibox`` APIs and is scheduled for Phase 2.

.. toctree::
   :maxdepth: 2

   browser-setup
   browser-use-cases
   browser-uninstall
