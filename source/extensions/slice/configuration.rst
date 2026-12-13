.. _slice-configuration:

Profile Configuration & Selection Rules
***************************************

Slice profiles are TOML files (usually stored under :file:`slices/*.toml` in
your project root). Every rule is declarative, versionable in Git, and
round-tripped cleanly by ``doxtr-slice tui``.

Selection Syntax (``[[include]]`` & ``[[exclude]]``)
====================================================

Both ``[[include]]`` and ``[[exclude]]`` select targets across RST (``.rst``) and
MyST Markdown (``.md``) sources using consistent selectors:

- **Exact docnames**: ``target = "networking/intro-networking"`` selects the
  document and, when ``sections`` is omitted, follows its child ``toctree``
  entries by default (``include_children = true``).
- **Glob patterns**: ``target = "networking/*"`` or ``target = "extensions/diagrams/**"``
  matches all matching documents.
- **Label targets**: ``target = "ref:doxtr-d2"`` resolves a Sphinx explicit label
  directly to the enclosing document or subsection.
- **Subsections**: ``sections = ["tcp", "udp"]`` restricts the document to the
  named section titles, slugs, labels, IDs, or hierarchical paths (such as
  ``"transport-layer/tcp"``). When ``sections`` is specified,
  ``include_children`` defaults to ``false``.
- **Subtracting sections or documents**: Use ``exclude_sections = ["internal-notes"]``
  inside an ``[[include]]`` block, or add top-level ``[[exclude]]`` blocks to
  remove specific pages or headings—even after ``auto_include`` closure.

Controlling Document Intros & Hierarchy
=======================================

Slice profiles support two structural modes controlled by ``[slice].structure``:

1. ``structure = "preserve"`` (Default)
---------------------------------------

Reconstructs minimal ancestor documents (Parts and Chapters from the root
``toctree`` down to each selected page) so cross-chapter breadcrumbs, Part
title-page artwork (``doxtr_parts``), and section numbering remain faithful to
the original handbook without pulling in unselected sibling chapters.

Use these toggles under ``[slice]`` and ``[[include]]``:

- ``include_intro = true | false``: Keep or strip the opening prose between a
  document's title and its first subheading (also toggleable per include rule).
- ``preserve_section_nesting = true | false``: Preserve intermediate parent
  headings around cherry-picked deep subsections (e.g. keep *Transport Layer*
  above *TCP*), or hoist picked subsections cleanly to top level inside the page.
- ``include_ancestor_body = true | false``: Keep or strip body text on
  auto-synthesized ancestor Part/Chapter index documents.
- ``replace_root_body = true | false``: Replace the root ``index.rst`` prose
  with ``[slice].preface`` (or remove stale intro paragraphs that mention
  excluded chapters).

2. ``structure = "custom"`` & Virtual Groups (``[[group]]``)
------------------------------------------------------------

Reorganizes selected documents in the exact order listed in the profile and lets
you bundle disparate topics under brand-new virtual **Part** or **Chapter**
index documents declared with ``[[group]]`` blocks:

- Top-level ``[[include]]`` entries appear directly in the sliced root
  ``toctree``.
- Each ``[[group]]`` synthesizes a virtual index document inside Sphinx's build
  doctreedir (no temporary files polluted in your ``source/`` directory) with
  its own ``id``, ``title``, optional ``preface``, and nested
  ``[[group.include]]`` entries.

Complete Annotated TOML Examples
================================

Example 1: Custom Handbook with Virtual Groups & Subsection Picking
-------------------------------------------------------------------

.. code-block:: toml
   :caption: slices/diagrams-primer.toml — custom curated guide from multiple Parts

   schema_version = 1

   [slice]
   name = "diagrams-primer"
   title = "Doxtr Diagrams & Getting Started Primer"
   subtitle = "Curated Architecture, Images, and D2 Extract"
   author = "Doxtr Team"
   version = "1.0"
   structure = "custom"
   include_intro = true
   preserve_section_nesting = true
   replace_root_body = true
   copy_source = false
   preface = "This curated excerpt focuses on core setup, image handling, and **D2** diagrams."

   [links]
   unresolved = "plain"
   plain_suffix = " (see full Doxtr documentation)"
   report = true

   [output]
   latex_toplevel_sectioning = "auto"

   [[group]]
   id = "orientation"
   title = "Orientation & Media"
   preface = "Start here to understand Doxtr builds and dual-scheme figures."

     [[group.include]]
     target = "guide/getting-started"
     sections = ["what-is-doxtr", "building-html-dual-light-dark-pdfs-and-epub3"]
     include_intro = false

     [[group.include]]
     target = "basics/images/images"
     sections = ["image-directive", "figure-directive"]
     include_intro = true

   [[group]]
   id = "diagrams"
   title = "Diagram Pipelines"

     [[group.include]]
     target = "extensions/diagrams/d2/d2"

Example 2: Preserved Hierarchy with Subtractive Exclusions & Auto-Include
-------------------------------------------------------------------------

.. code-block:: toml
   :caption: slices/routing-with-deps.toml — preserve structure + transitive closure

   schema_version = 1

   [slice]
   name = "routing-with-deps"
   title = "MPLS & Transport Reference"
   structure = "preserve"
   include_ancestor_body = true

   [links]
   unresolved = "auto_include"
   auto_include_depth = 2
   report = true

   [[include]]
   target = "networking/routing/intro-mpls"
   include_children = true

   [[include]]
   target = "networking/intro-networking"
   sections = ["tcp", "udp"]
   exclude_sections = ["osi-model"]

   [[exclude]]
   target = "networking/routing/bgp"

Example 3: Project-Level ``[slices]`` Table in :file:`doxtr.toml`
-----------------------------------------------------------------

Configure where ``doxtr-cli`` and ``doxtr-slice`` look for slice profiles and
where isolated builds are written:

.. code-block:: toml
   :caption: doxtr.toml

   [slices]
   directory = "slices"
   build_subdir = "slices"
