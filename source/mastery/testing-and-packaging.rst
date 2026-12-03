****************************************
Testing, Visual Previews & Packaging
****************************************

Before publishing a custom color theme or layout theme core, verify both
**programmatic invariants** (accessibility contrast, brand isolation, clean EPUB
XML) and **rendered visual output** across HTML, LuaLaTeX PDF (light & dark),
and EPUB3.

Automated ``pytest`` Checks
===========================

Test both **your own defaults** and **cross-theme combinations** (pairing a
color theme with Core + Aubergine layouts, or pairing a layout core with Core +
Aubergine + Solarized palettes):

.. code-block:: python
   :caption: tests/test_custom_theme.py — Essential theme checks

   from doxtr_theme_core import (
       get_brand_theme,
       get_contrast_ratio,
       resolve_wcag_palette,
   )
   from doxtr_html_theme_core import THEME_SPEC_FORBIDDEN_HTML_OPTIONS


   def test_wcag_contrast_and_guardrails():
       spec = get_brand_theme("acme")
       assert spec is not None

       # Ensure forbidden per-project HTML options were not hardcoded in ThemeSpec
       for forbidden in THEME_SPEC_FORBIDDEN_HTML_OPTIONS:
           assert not spec.html_options.get(forbidden)

       # Verify light and dark palettes meet WCAG AA (>= 4.5:1)
       for is_dark, pal in ((False, spec.light.to_semantic_dict()), (True, spec.dark.to_semantic_dict())):
           resolved = resolve_wcag_palette(pal, is_dark=is_dark, wcag_level=4.5)
           assert get_contrast_ratio(resolved["text"], resolved["page"]) >= 4.5
           assert get_contrast_ratio(resolved["on_primary"], resolved["primary"]) >= 4.5

For EPUB builds, also verify inside the generated ``.epub`` zip archive:

- ``_static/doxtr-epub-tokens.css`` and your stylesheet exist.
- ``_static/doxtr-core.js`` is **not** present.
- Every ``.xhtml``, ``.svg``, ``.opf``, ``.xml``, and ``.ncx`` entry parses as
  valid XML via ``xml.etree.ElementTree.fromstring``.

For dark-mode PDFs, verify that page 2+ preserve the dark background color
(``ddpagebackground``) rather than reverting to white after the title page.

Visual Verification with ``doxamples`` & ``doxtr preview``
==========================================================

The `doxtr/doxamples <https://github.com/doxtr/doxamples>`_ repository is a
compact visual showcase exercising every Sphinx and Doxtr extension specifically
for testing themes side by side. Run ``doxtr preview`` inside
``doxtr/reactor:0.1.12`` against ``doxamples``:

.. code-block:: bash

   doxtr preview \
     --project-dir /workspaces/docs/doxamples-dev \
     --theme-ext doxtr_theme_acme \
     --theme-name doxtr-theme-acme \
     --artifacts all \
     --pdf-pngs \
     --out-dir ./previews \
     --prefix doxamples-acme

This single command produces:

- ``doxamples-acme-light.pdf`` & ``doxamples-acme-dark.pdf`` (with margin
  ``PREVIEW`` stamps and automatic text marker checks)
- ``doxamples-acme-light.png`` & ``doxamples-acme-dark.png`` (busy-page PDF
  rasterizations)
- ``doxamples-acme-html-light.png`` & ``doxamples-acme-html-dark.png``
  (headless Chromium CDP viewport captures)
- ``doxamples-acme.epub`` plus ``doxamples-acme-epub-light.png`` &
  ``doxamples-acme-epub-dark.png``

Packaging & Release Checklist
=============================

1. **Include non-Python data**: List CSS/HTML/JS files (``theme.conf``,
   ``*.html``, ``partials/*.html``, ``static/*``), LaTeX templates
   (``*.tex_t``, ``latex_styles/**/*.tex_t``), and bundled assets/fonts
   (``assets/*.png``, ``fonts/*.ttf``) under ``[tool.setuptools.package-data]``
   in :file:`pyproject.toml`.
2. **Track preview PNGs with Git LFS**: Add ``*.png filter=lfs diff=lfs merge=lfs -text``
   to :file:`.gitattributes` and check out with ``lfs: true`` in GitHub Actions.
3. **Verify clean public sync**: When using the ``-dev`` / ``master-repo``
   layout, sync only extension source, package assets, tests, and workflows into
   ``master-repo/`` before tagging and releasing to PyPI.
