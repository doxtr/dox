.. _xlink-browser-extension:

*****************************
Doxtr XLink Browser Extension
*****************************

The **Doxtr XLink Browser Extension** brings ``doxtr-xlink`` bookmark authoring
directly into your daily web browser across **Chrome, Brave, Edge, Vivaldi,
Chromium, Arc, and Firefox** on **macOS, Linux, and Windows**.

Instead of scattering links across isolated browser profiles, every saved page
or right-clicked link lands directly inside plain-text ``.xlink`` files (or an
AI classification queue) in any folder you pick — such as a Git-managed Sphinx
``docs/source/xlinks/`` repository.

.. d2:: browser_extension_architecture.d2
   :caption: End-to-end architecture supporting both Container Mode (Podman/Docker + doxtr/reactor) and the One-Step Bundled Installer.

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
     - Pick any local or container-mounted directory via the native OS folder
       picker or the built-in in-browser Container Directory Browser.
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

Two Minimal Setup Paths
=======================

.. list-table:: Choosing Your Setup Option
   :header-rows: 1
   :widths: 26 37 37

   * - Dimension
     - Option 1: Container Mode
     - Option 2: Smart One-Step Bundled Installer
   * - Best for
     - Users running VS Code ``.devcontainer`` or Podman/Docker with ``doxtr/reactor``
     - Desktop users wanting interactive auto-detect + standalone install
   * - Host Python required?
     - **No** (``doxtr-xlink-host`` runs inside ``doxtr/reactor`` / Dev Container)
     - Reuses detected Python/``uv`` or installs isolated Python 3.12 automatically
   * - Browser setup
     - Deterministic local ID (``jfijnbjlnnbgkcfaegpofhelmgecomkp``) or Store ID
     - Bundled unpacked files or 1-click Browser Store External Extension

.. note::

   **Apple Safari** does not implement the WebExtensions ``bookmarks`` or
   ``omnibox`` APIs and is scheduled for Phase 2.

.. toctree::
   :maxdepth: 2

   browser-setup
   browser-use-cases
   browser-uninstall
