*********
Extending
*********

Doxtr is designed so teams can add custom Sphinx extensions, extend the ``dd:``
color DSL, register dark-mode asset swaps for custom directives, or build custom
brand themes and layout theme cores without modifying core packages.

.. seealso::

   For complete step-by-step guides on building **custom color themes** and
   **custom HTML/PDF/EPUB layout theme cores**, see Part IV:
   :doc:`../mastery/mastery`.

Defining a Custom Brand Theme (Quick Overview)
==============================================

Wrap a :class:`doxtr_theme_core.ThemeSpec` inside a lightweight Sphinx
extension and register it with ``setup_brand_theme``:

.. code-block:: python

   from doxtr_theme_core import (
       BrandConfig,
       ColorPalette,
       FontSpec,
       ThemeSpec,
       register_brand_theme,
       setup_brand_theme,
   )

   MY_BRAND = ThemeSpec(
       name="acme",
       light=ColorPalette(primary="#1E3A8A", secondary="#0F766E", accent="#D97706", page="#FFFFFF"),
       dark=ColorPalette(primary="#93C5FD", secondary="#5EEAD4", accent="#FBBF24", page="#111827"),
       fonts=FontSpec(
           main_font="Ubuntu",
           sans_font="Ubuntu",
           mono_font="Ubuntu Mono",
       ),
       branding=BrandConfig(name="acme", display_name="Acme Engineering"),
       ai_guidance="Use cobalt primary headers and keep diagrams in light/dark pairs.",
   )
   register_brand_theme(MY_BRAND)


   def setup(app):
       setup_brand_theme(app, "acme")
       return {"version": "0.1.0", "parallel_read_safe": True}

See :doc:`../mastery/color-themes` for bundling fonts, logos, Pygments styles,
and PDF/EPUB defaults.

Registering Custom ``-user`` Layouts
===================================

To customize how containers, admonitions, or chrome are rendered while keeping a
brand's colors and fonts:

1. Create ``doxtr_html_layout_user`` (calling ``app.setup_extension("doxtr_html_layout_core")``
   and ``app.add_html_theme("doxtr_user", ...)``) or ``doxtr_pdf_layout_user``.
2. Enable both extensions in ``conf.py``:

.. code-block:: python

   extensions = ["doxtr_theme_aubergine", "doxtr_html_layout_user"]
   html_theme = "doxtr_user"

Detailed HTML, PDF, and EPUB layout contracts live in
:doc:`../mastery/layout-themes-html`, :doc:`../mastery/layout-themes-pdf`, and
:doc:`../mastery/layout-themes-epub`.

Adding Custom Render Formats (e.g. ``epub`` or ``swift``)
=========================================================

Format layouts integrate via ``doxtr_theme_core.register_layout`` and the
``doxtr.layouts`` entry point group:

.. code-block:: python

   from doxtr_theme_core import register_layout

   register_layout("swift", "atlas", "doxtr_swift_layout_atlas")

Whenever ``setup_brand_theme`` runs, it resolves and auto-loads any matching
format layout extension or falls back to its corresponding ``-core`` layout.

Custom ``dd:`` Color Operations
===============================

Extensions can register custom transformations at runtime via
``doxtr_theme_core.register_color_operation(name, fn)``:

.. code-block:: python

   from doxtr_theme_core import register_color_operation

   register_color_operation("upper", lambda hex_color, arg: hex_color.upper())

Registering Dark-File-Swap Directives
=====================================

If you write a Sphinx directive that references external diagram or asset files
(such as ``.. mydiagram:: arch.mysrc`` or ``:file: arch.mysrc``), register it
with ``register_dark_swap_directive`` so ``doxtr-theme-core`` swaps in
``arch_dark.mysrc`` automatically during dark LaTeX/PDF builds:

.. code-block:: python

   from doxtr_theme_core import register_dark_swap_directive

   register_dark_swap_directive("mydiagram", file_options=["file"])

Development Workflow (``-dev`` and ``master-repo``)
===================================================

Every Doxtr extension follows the split-repo convention:

- Develop, test, and run agent workflows inside ``<project>-dev/``.
- Keep ``master-repo/`` and ``.pi/`` listed in ``.gitignore`` inside ``-dev``.
- Sync clean package source and tests (excluding agent artifacts) into
  ``master-repo/<project>/`` before creating a public release tag.
