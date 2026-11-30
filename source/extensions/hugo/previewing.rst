Previewing locally
===================

With the default ``doxtr_hugo_emit_skeleton = "full"``, the output in
``build/hugo/`` is a self-contained, runnable Hugo site: the builder's
``finish()`` step emits ``hugo.toml`` and a minimal ``layouts/`` directory
alongside ``content/``.

.. code-block:: bash

   # Build the Hugo site (either form works)
   make hugo                               # -> build/hugo/
   # or:
   sphinx-build -b hugo source build/hugo

   # Preview it (requires the default emit_skeleton = "full")
   cd build/hugo
   hugo server

Notes
-----

- The output lands in **``build/hugo/``** (the ``make``/``sphinx-build``
  ``BUILDDIR``), which is runnable because the skeleton was emitted.
- ``hugo server`` requires ``doxtr_hugo_emit_skeleton = "full"`` (the default).
  In ``content-only`` mode there is no ``hugo.toml``/``layouts/``, so previewing
  happens from within your own Hugo project after you copy ``content/**`` into
  it.
- Drafts: pages are emitted with ``draft = false``, so plain ``hugo server``
  shows them. ``hugo server -D`` is only needed if you later set pages to draft
  via ``doxtr_hugo_extra_front_matter`` or per-page front matter.

Using a real Hugo theme
-----------------------

The ``full`` skeleton ships only minimal fallback ``layouts/`` so the site runs
with no external theme. To preview with a real theme, use ``content-only`` mode
and drop the emitted ``content/**`` into a Hugo project that already has the
theme configured:

.. code-block:: python

   # conf.py
   doxtr_hugo_emit_skeleton = "content-only"

.. code-block:: bash

   sphinx-build -b hugo source build/hugo
   cp -r build/hugo/content/* my-hugo-site/content/
   cd my-hugo-site
   hugo server

If your theme does not provide an ``admonition`` shortcode, set
``doxtr_hugo_admonitions = "html"`` so admonitions render as self-contained
HTML.
