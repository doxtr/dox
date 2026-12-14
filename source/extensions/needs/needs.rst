************
sphinx-needs
************

Sphinx-needs is an extension for Sphinx that allows you to model requirements, specifications, and other needs in your documentation. It provides a set of directives and roles that you can use to create and manage your needs, and it also provides a set of templates that you can use to display your needs in different ways.

Configuration
=============

To use the :code:`sphinx-needs` extension, add ``"sphinx_needs"`` to the list
of extensions in your :file:`conf.py` file:

.. code-block:: python
   :caption: conf.py options for sphinx-needs

    extensions = [
        # ...
        "sphinx_needs",
    ]

You can also configure the extension by adding settings to your :file:`conf.py`
file. Here is a basic configuration used in this project:

.. code-block:: python
   :caption: conf.py options for sphinx-needs

   ######################################
   #     sphinx-needs configuration     #
   ######################################

   needs_build_json = True
   needs_types = [
      {
         "directive": "dr",
         "title": "Decision Record",
         "prefix": "_DR",  # prefix for auto-generated IDs
         "style": "rectangle", # style for the type in diagrams
         "color": "#BFD8D2", # color for the type in diagrams
      },
      {
         "directive": "req",
         "title": "Requirement",
         "prefix": "REQ-",
         "style": "node",
         "color": "#99CCFF",
      },
      {
         "directive": "spec",
         "title": "Specification",
         "prefix": "SPEC-",
         "style": "node",
         "color": "#FEDCD2",
      },
   ]
   needs_id_regex = r'^[a-zA-Z0-9_-]+$'  # IDs can only contain letters, numbers, underscores, and hyphens

   # Available from sphinx-needs 7.0.0
   needs_fields = {
      "xlink": {
         "description": "Documentation link",
         "schema": {
               "type": "string",
         },
         "nullable": True
      },
      "documentation": {
         "description": "Documentation link",
         "schema": {
               "type": "string",
         },
         "nullable": True
      },
      "python-docs": {
         "description": "Python documentation link",
         "schema": {
               "type": "string",
         },
         "nullable": True
      },
      "duration": {
         "description": "Estimated task duration in days (used by needgantt)",
         "schema": {
               "type": "integer",
         },
         "nullable": True
      },
      "completion": {
         "description": "Completion percentage 0-100 (used by needgantt)",
         "schema": {
               "type": "integer",
         },
         "nullable": True
      },
   }

   # Integrates sphinx-needs fields with doxtr-xlink
   xlink_needs_string_link_options = ['xlink', 'documentation']

WCAG Light & Dark Theme Integration
===================================

All Doxtr theme packages automatically theme ``sphinx-needs`` cards,
``.. needtable::`` tables, and metadata badges in both light and dark modes
using ``doxtr_theme_core.resolve_container_colors``:

- **HTML**: ``doxtr-html-layout-core`` (``doxtr-needs.css``) and
  ``doxtr-html-layout-atlas`` (``doxtr-atlas-needs.css``) skin need
  headers, surface cells, and badges with WCAG-checked ``--dd-*`` tokens.
- **EPUB3**: ``doxtr-epub-layout-core`` emits ``doxtr-epub-needs.css`` with
  explicit light, dark, and Apple Books night selectors.
- **PDF (LuaLaTeX)**: ``doxtr-pdf-layout-core`` and
  ``doxtr-pdf-layout-atlas`` resolve ``needs`` dictionaries via ``dd:``
  expressions (including ``dd:primary:contrast:fg:page``) for crisp light and
  dark need boxes.
- **Diagrams & Charts (``doxtr-image-theme``)**: ``.. needflow::``,
  ``.. needgantt::``, ``.. needbar::``, and ``.. needpie::`` automatically
  generate transparent backgrounds and WCAG-checked light/dark variants in
  HTML, EPUB3, and PDF that switch automatically when toggling light/dark mode.

Usage
=====

You can model requirements, specifications, and other needs in your documentation using the :code:`sphinx-needs` extension.

A need can e.g. be a decision record, a requirement, a specification, or any other type of need that you want to document. You can create a need using the :code:`.. need::` directive, and you can specify the type of need using the :code:`:type:` option. For example, if you want to create a decision record, you can use the following directive:

.. dr:: My decision
   :id: DR-0001
   :xlink: [[ xlink('drawio-github-releases') ]]; [[ xlink('drawio-home') ]]

   This is a decision that I have made, and I want to document it in my documentation. I can use the :code:`.. dr::` directive to create a decision, and then I can reference it throughout my documentation.

   :xlink:`drawio-github-releases`

Many different options are available for needs, and you can also create your own custom fields. For example, you can create a custom field called :code:`documentation`, which can be used to link to documentation related to the need. You can then use this field in your needs, and it will be processed by the xlink extension, so you can use it to create links to your documentation. For example:

.. dr:: My second decision
   :id: DR-0002
   :documentation: [[ xlink('drawio-github-releases, drawio-home') ]]

   This is a decision that I have made, and I want to document it in my documentation. I can use the :code:`.. dr::` directive to create a decision, and then I can reference it throughout my documentation.

   :xlink:`drawio-home`

If you try to use a field that is not configured as a xlink field, you will get an error. For example, if you try to use the :code:`python-docs` field as a xlink field, you will get an error, because it is not configured as a xlink field in the :code:`xlink_needs_string_link_options` setting. For example:

.. dr:: My third decision
   :id: DR-0003
   :python-docs: [[ xlink('python-docs') ]]; [[ xlink('drawio-github-releases, drawio-home') ]]

   .. note:: This must fail, as 'python-docs' is not configured as a xlink field.

   :xlink:`python-docs`

Diagrams and Charts (``needflow``, ``needgantt``, ``needbar``)
==============================================================

``sphinx-needs`` includes directives to visualize relationships, delivery
schedules, and aggregate statistics directly from documented needs. With
``doxtr-image-theme`` active, each diagram and chart renders with a transparent
background and generates paired light/dark assets that automatically follow the
active theme mode.

The examples below track a compact four-item pipeline tagged ``diagram-demo``:

.. req:: Parse Pipeline Metadata Schema
   :id: REQ-DOC-01
   :status: implemented
   :tags: diagram-demo
   :duration: 4
   :completion: 100

   Extract structured identifiers, links, durations, and completion fields for
   downstream flow and Gantt rendering.

.. spec:: Generate Dual-Mode Diagram Assets
   :id: SPEC-DOC-02
   :status: implemented
   :tags: diagram-demo
   :links: REQ-DOC-01
   :duration: 6
   :completion: 100

   Emit transparent SVG charts in HTML/EPUB and adapted PNG/PDF figures in
   LaTeX for light and dark palettes.

.. dr:: Enlist WCAG Contrast Tokens for Needs Diagrams
   :id: DR-DOC-03
   :status: in_progress
   :tags: diagram-demo
   :links: SPEC-DOC-02
   :duration: 5
   :completion: 70

   Derive accessible foreground, stroke, and node fill pairs from the active
   theme reference background.

.. spec:: Verify Runtime Theme Mode Switching
   :id: SPEC-DOC-04
   :status: open
   :tags: diagram-demo
   :links: DR-DOC-03
   :duration: 4
   :completion: 20

   Confirm light and dark SVG containers swap seamlessly when toggling the
   documentation color scheme.

Flow Diagrams (``needflow``)
----------------------------

Use ``.. needflow::`` to draw interactive dependency graphs across needs:

.. code-block:: rst

   .. needflow:: Documentation Pipeline Flow
      :tags: diagram-demo
      :show_legend:

.. needflow:: Documentation Pipeline Flow
   :tags: diagram-demo
   :show_legend:

Gantt Schedules (``needgantt``)
-------------------------------

Use ``.. needgantt::`` to visualize scheduled durations, completion progress,
and sequential dependencies driven by ``:starts_after_links:``:

.. code-block:: rst

   .. needgantt:: Documentation Pipeline Schedule
      :tags: diagram-demo
      :start_date: 2026-06-01
      :starts_after_links: links
      :show_legend:

.. needgantt:: Documentation Pipeline Schedule
   :tags: diagram-demo
   :start_date: 2026-06-01
   :starts_after_links: links
   :show_legend:

Bar Charts (``needbar``)
------------------------

Use ``.. needbar::`` to summarize counts across needs filters as stacked or
grouped Matplotlib charts:

.. code-block:: rst

   .. needbar:: Pipeline Needs by Type and Status
      :tags: diagram-demo
      :separator: ;
      :xlabels: Requirement, Specification, Decision Record
      :ylabels: Active, Completed
      :legend:
      :stacked:

      type == 'req' and status in ['open', 'in_progress']; type == 'spec' and status in ['open', 'in_progress']; type == 'dr' and status in ['open', 'in_progress']
      type == 'req' and status == 'implemented'; type == 'spec' and status == 'implemented'; type == 'dr' and status == 'implemented'

.. needbar:: Pipeline Needs by Type and Status
   :tags: diagram-demo
   :separator: ;
   :xlabels: Requirement, Specification, Decision Record
   :ylabels: Active, Completed
   :legend:
   :stacked:

   type == 'req' and status in ['open', 'in_progress']; type == 'spec' and status in ['open', 'in_progress']; type == 'dr' and status in ['open', 'in_progress']
   type == 'req' and status == 'implemented'; type == 'spec' and status == 'implemented'; type == 'dr' and status == 'implemented'
