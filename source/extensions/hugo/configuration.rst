Configuration
=============

All configuration is set in your Sphinx ``conf.py`` using the ``doxtr_hugo_*``
config values. Every key, its default, and its accepted values are listed below.

Output shape
------------

.. confval:: doxtr_hugo_front_matter

   *Default:* ``"toml"`` — one of ``toml``, ``yaml``, ``json``.

   Front-matter format emitted at the top of each Markdown file. TOML (``+++``)
   is the default, matching the Hugo ecosystem convention.

.. confval:: doxtr_hugo_bundle_mode

   *Default:* ``"leaf"`` — one of ``leaf``, ``flat``.

   ``leaf`` emits each document as a Hugo leaf bundle (``<path>/index.md`` with
   co-located assets). ``flat`` emits ``content/<slug>.md`` single files with
   shared assets, for themes that expect that layout.

.. confval:: doxtr_hugo_emit_skeleton

   *Default:* ``"full"`` — one of ``full``, ``content-only``.

   ``full`` emits a self-contained, runnable Hugo site (``hugo.toml`` plus
   minimal ``layouts/``). ``content-only`` emits only ``content/**`` for
   dropping into an existing Hugo project.

Images and diagrams
-------------------

.. confval:: doxtr_hugo_image_format

   *Default:* ``"auto"`` — one of ``auto``, ``svg``, ``png``, ``webp``.

   Preferred output format for rendered diagrams and figures. ``auto`` prefers
   SVG where safe and falls back to the raster format below.

.. confval:: doxtr_hugo_raster_fallback

   *Default:* ``"png"`` — one of ``png``, ``webp``.

   Raster format used when SVG is unavailable or unsafe.

.. confval:: doxtr_hugo_process_images

   *Default:* ``False``.

   When ``True``, force raster output so images can flow through Hugo's own
   asset pipeline on the consumer side.

.. confval:: doxtr_hugo_math

   *Default:* ``"png"`` — one of ``png``, ``mathjax``, ``mathml-passthrough``.

   How math is emitted. ``png`` pre-renders formulas to images (no client-side
   JavaScript). ``mathjax`` emits delimiters for client-side MathJax.
   ``mathml-passthrough`` emits MathML verbatim.

.. confval:: doxtr_hugo_on_missing_backend

   *Default:* ``"warn-passthrough"`` — one of ``warn-passthrough``,
   ``warn-skip``, ``error``.

   What to do when a diagram backend binary is missing. See
   :doc:`diagrams-and-math`.

Links and rendering
-------------------

.. confval:: doxtr_hugo_link_style

   *Default:* ``"relref"`` — one of ``relref``, ``relative``.

   ``relref`` emits Hugo ``relref`` shortcodes for ``:doc:``/``:ref:``
   cross-references (resolved and validated by Hugo at build time).
   ``relative`` emits plain relative Markdown links.

.. confval:: doxtr_hugo_admonitions

   *Default:* ``"shortcode"`` — one of ``shortcode``, ``html``.

   ``shortcode`` emits ``{{< admonition type "title" >}}`` shortcodes (requires
   the shipped shortcode, or one provided by your theme). ``html`` emits
   self-contained ``<div class="admonition type">`` markup, which is portable to
   themes that do not provide an admonition shortcode.

.. confval:: doxtr_hugo_tables

   *Default:* ``"auto"`` — one of ``auto``, ``html``.

   ``auto`` emits GFM pipe tables and falls back to raw HTML only for tables
   with spanning cells. ``html`` forces raw-HTML tables everywhere.

.. confval:: doxtr_hugo_title_heading

   *Default:* ``"frontmatter"`` — one of ``frontmatter``, ``body``.

   ``frontmatter`` carries the page's leading top-level heading in the ``title``
   front matter and omits it from the Markdown body, so a theme that renders
   ``.Title`` does not show the title twice. Deeper headings (``##`` and below)
   are always kept. ``body`` restores the legacy behaviour of writing the
   leading ``# Title`` into the body, for a theme that does not render
   ``.Title`` itself.

Site skeleton
-------------

.. confval:: doxtr_hugo_base_url

   *Default:* ``"/"``.

   The ``baseURL`` written into the generated ``hugo.toml`` (only used when
   ``doxtr_hugo_emit_skeleton = "full"``).

.. confval:: doxtr_hugo_extra_front_matter

   *Default:* ``{}``.

   A mapping merged into the front matter of every page. Useful for setting
   site-wide defaults such as a layout or type.

Theme configuration
-------------------

Configure a Hugo theme once in ``conf.py`` and have ``sphinx-build -b hugo``
emit a complete, version-controllable Hugo site whose ``hugo.toml`` is already
wired for that theme. See the README section "Configuring a theme" for the full
workflow.

.. confval:: doxtr_hugo_theme

   *Default:* ``None``.

   Selects a theme. May be a shipped profile name (``archie``,
   ``hugo-terminal``, ``hyde``, ``risotto``, ``notepadium``, ``hugo-book``,
   ``docsy``) whose edition/toolchain/config is captured so the output just
   works, or any other theme name (emitted with core defaults plus your
   ``doxtr_hugo_theme_config``). ``None`` emits the built-in skeleton only.

.. confval:: doxtr_hugo_theme_config

   *Default:* ``{}``.

   A mapping deep-merged into the generated ``hugo.toml``. It has the highest
   precedence: core defaults, then the theme profile, then this (you win).

.. confval:: doxtr_hugo_theme_source

   *Default:* ``{}``.

   Overrides how the theme is obtained, as a mapping such as
   ``{"kind": "module", "url": "github.com/google/docsy"}``. ``kind`` is one of
   ``module`` (a Hugo Module, the default), ``submodule``, ``vendor``, or
   ``path``. When empty, the shipped profile's source (or a plain theme name)
   is used.

.. confval:: doxtr_hugo_theme_overlay_dir

   *Default:* ``".doxtr/hugo"`` (confdir-relative).

   A sidecar overlay directory copied verbatim into the output on top of the
   emitted site (your files win) — the escape hatch for anything the
   declarative config cannot express (raw config fragments, partial template
   overrides, static assets). It is auto-excluded from Sphinx's document scan,
   so its files are never parsed as reStructuredText.

.. confval:: doxtr_hugo_theme_hook

   *Default:* ``None``.

   An opt-in ``"package.module:callable"`` string run last, after all files are
   written, for programmatic post-processing. The callable is invoked with
   ``outdir``, ``config``, and ``app``.

Example
-------

.. code-block:: python

   # conf.py
   extensions = ["doxtr_hugo"]

   # Emit YAML front matter and portable HTML admonitions, drop the site
   # skeleton (content-only for an existing Hugo project), and tag every page.
   doxtr_hugo_front_matter = "yaml"
   doxtr_hugo_admonitions = "html"
   doxtr_hugo_emit_skeleton = "content-only"
   doxtr_hugo_extra_front_matter = {"type": "docs"}
