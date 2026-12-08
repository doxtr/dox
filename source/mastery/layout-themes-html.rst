**********************************
Creating an HTML Layout Theme Core
**********************************

An **HTML format layout** (such as ``doxtr-html-layout-atlas`` or a
custom ``doxtr-html-layout-user``) defines **structure, DOM chrome, navigation,
interactivity, and responsive layout**, while consuming all colors, fonts,
logos, and Pygments palettes dynamically from ``doxtr-theme-core`` and
``doxtr-html-layout-core``.

Because layout and visual identity are strictly decoupled, any brand theme
(``doxtr_theme_core``, ``doxtr_theme_aubergine``, ``doxtr_theme_solarized``,
or a user ``ThemeSpec``) automatically themes your custom HTML layout without
editing a single line of your templates or CSS.

Package Layout
==============

.. code-block:: text

   doxtr-html-layout-ocean/
   ├── pyproject.toml
   └── doxtr_html_layout_ocean/
       ├── __init__.py
       ├── theme.conf
       ├── layout.html
       ├── partials/
       │   ├── header.html
       │   └── sidebar_left.html
       └── static/
           ├── doxtr-ocean.css
           └── doxtr-ocean.js

Step 1: ``theme.conf`` & Sphinx Entry Points
============================================

Inherit from ``doxtr_core`` so your theme automatically inherits the zero-FOUC
theme switcher script, ``doxtr-tokens.css``, accessible focus/skip links, image
dark-mode swapping, and Pygments WCAG enforcement.

.. code-block:: ini
   :caption: doxtr_html_layout_ocean/theme.conf

   [theme]
   inherit = doxtr_core
   stylesheet = doxtr-ocean.css
   pygments_style = friendly
   pygments_dark_style = monokai

   [options]
   show_prev_next = true
   show_toc = true
   show_nav = true
   navigation_depth = 4
   color_scheme_toggle = true
   show_full_width_toggle = true
   show_sidebar_toggles = true
   # MUST remain empty by default (owned by user conf.py and doxtr test):
   short_name =
   brand_name =
   announcement_banner =

Register the Sphinx theme name(s) in :file:`pyproject.toml` so users can set
``html_theme = "doxtr_ocean"`` without even adding your extension to
``extensions``:

.. code-block:: toml
   :caption: pyproject.toml

   [project.entry-points."sphinx.html_themes"]
   doxtr_ocean = "doxtr_html_layout_ocean"
   doxtr_html_layout_ocean = "doxtr_html_layout_ocean"

   [project.entry-points."doxtr.layouts"]
   ocean = "doxtr_html_layout_ocean"

   [tool.setuptools]
   include-package-data = true

   [tool.setuptools.package-data]
   doxtr_html_layout_ocean = ["theme.conf", "*.html", "partials/*.html", "static/*"]

Step 2: Extension ``setup(app)`` & Builder Isolation
====================================================

Your ``__init__.py`` must obey four essential rules:

1. **Depend on ``doxtr_html_layout_core``**: Call
   ``app.setup_extension("doxtr_html_layout_core")``.
2. **Respect foreign brands**: Only activate your companion brand palette if the
   active brand is still ``"core"`` and the user did not supply
   ``doxtr_theme_brand`` / ``doxtr_theme_spec``
   (``if active.name == "core" and not has_explicit_brand_config(app.config): ...``).
   Otherwise ``doxtr_theme_solarized`` or a custom ``ThemeSpec`` would be
   clobbered when ``html_theme`` loads.
3. **Guard all hooks with ``_is_html_builder(app)``**: Check both that the
   builder is an HTML builder (not EPUB) and that ``THEME_DIR`` is in
   ``builder.theme.get_theme_dirs()`` so your JS/CSS never leaks into
   ``doxtr_core`` or third-party HTML themes.
4. **Integrate optional extensions conditionally**: E.g., inject custom
   ``sphinx-needs`` CSS only when ``_has_sphinx_needs(app)`` is true.

.. code-block:: python
   :caption: doxtr_html_layout_ocean/__init__.py

   from pathlib import Path
   from typing import Any

   from doxtr_theme_core import (
       activate_brand_theme,
       get_active_theme,
       has_explicit_brand_config,
       register_layout,
   )

   __version__ = "0.1.0"
   THEME_DIR = Path(__file__).resolve().parent
   HTML_BUILDERS = frozenset({"html", "dirhtml", "singlehtml", "readthedocs"})

   # Optional: bind to a companion brand if desired
   register_layout("html", "ocean", "doxtr_html_layout_ocean", html_theme_name="doxtr_ocean")


   def _is_html_builder(app: Any) -> bool:
       builder = getattr(app, "builder", None)
       if builder is None:
           return False
       name = str(getattr(builder, "name", "") or "").lower()
       if name.startswith("epub"):
           return False
       if getattr(builder, "format", None) != "html" and name not in HTML_BUILDERS:
           return False
       theme = getattr(builder, "theme", None)
       if theme is not None and hasattr(theme, "get_theme_dirs"):
           dirs = {Path(str(d)).resolve() for d in theme.get_theme_dirs()}
           return THEME_DIR.resolve() in dirs
       return True


   def _on_builder_inited(app: Any) -> None:
       if not _is_html_builder(app):
           return
       app.add_js_file("doxtr-ocean.js", priority=650)


   def setup(app: Any) -> dict[str, Any]:
       app.setup_extension("doxtr_html_layout_core")

       # Preserve any brand already chosen by the user (e.g. Solarized, Aubergine, custom)
       active = get_active_theme(app.config)
       if active.name == "core" and not has_explicit_brand_config(app.config):
           # Optional: activate_brand_theme(app, "ocean") if you ship a companion brand
           pass

       app.add_html_theme("doxtr_ocean", str(THEME_DIR))
       app.add_html_theme("doxtr_html_layout_ocean", str(THEME_DIR))
       app.connect("builder-inited", _on_builder_inited)
       return {"version": __version__, "parallel_read_safe": True, "parallel_write_safe": True}

Mandatory HTML Theme Author Contracts
=====================================

``doxtr-html-layout-core`` publishes explicit author contracts (accessible at
runtime via ``doxtr_html_layout_core.get_html_theme_author_guidance()``):

1. **Header Title Ownership**: Your top-left brand link and mobile drawer
   heading MUST render the user project's title via
   ``{{ (doxtr_header_title or theme_brand_name or shorttitle)|e }}``. Never
   hardcode your theme's name in templates and never set ``short_name`` or
   ``brand_name`` in ``theme.conf`` or ``ThemeSpec.html_options``.
2. **Announcement Banner (``announcement_banner``)**: Every Doxtr HTML theme
   must support ``announcement_banner`` and leave it **empty by default** (used
   by end-user ``conf.py`` notices or ``doxtr test`` staging builds). Inheriting
   ``doxtr_core`` provides ``{% block announcement %}`` in ``layout.html``. If
   you override ``{% block header %}``, preserve ``{{ self.announcement() }}``
   above ``.doxtr-skip-link``.
3. **Logos & Light/Dark Toggle**: Use ``doxtr_logo_light_url``,
   ``doxtr_logo_dark_url``, and ``doxtr_logo_auto_invert`` on your header
   ``<img>`` tag, and attach ``data-doxtr-theme-toggle`` to your theme toggle
   button so ``doxtr-core.js`` updates ``color-scheme``, Pygments stylesheets,
   and ``_dark`` images automatically.
4. **Bundled Web Fonts**: Never assume browsers have ``doxtr/reactor`` fonts
   installed locally. Consume ``--dd-font-sans``, ``--dd-font-heading``, and
   ``--dd-font-mono`` from ``doxtr-tokens.css``, and ensure any companion brand
   or custom CSS font family bundles its font files in ``package-data`` +
   ``FontSpec.registered_families`` so ``doxtr-html-layout-core`` copies them
   into :file:`_static/fonts/` with matching ``@font-face`` rules.
5. **Always-Reachable Site-Wide XLink Search**: Never intercept ``Cmd+/`` or
   ``Ctrl+/`` inside theme capture-phase keydown listeners; keep fixed
   ``z-index: 2100`` overlays unclipped by header/root stacking contexts; and,
   when ``doxtr_xlink_global_search`` is truthy in the template context,
   render a ``data-doxtr-open-xlink-search`` trigger (for example in the search
   modal header) so readers can also open the global XLink dialog by click.
6. **Social Media Dropdown**: Render ``doxtr_social_links`` via a compact
   ``.doxtr-social-menu`` network dropdown (with ``[service-icon] Label`` items)
   using ``repo_url`` automatically as a fallback when ``social_links`` is unset.
7. **Keyboard Theme Toggle**: Attach
   ``data-doxtr-theme-shortcut="{{ theme_color_scheme_shortcut|default('t')|e }}"``
   to ``[data-doxtr-theme-toggle]`` so ``doxtr-core.js`` toggles light/dark
   mode while safely suppressing keypresses inside inputs and open dialogs.

Writing Brand-Agnostic ``@layer theme`` CSS
===========================================

``doxtr-core.css`` declares CSS cascade layers in the order
``@layer reset, base, theme, components, utilities;``. Put your layout chrome
inside ``@layer theme`` and reference **only** ``--dd-*`` custom properties
(with ``color-mix(in oklab, ...)`` rather than raw hex colors):

.. code-block:: css
   :caption: doxtr_html_layout_ocean/static/doxtr-ocean.css

   @layer theme, components, utilities;

   @layer theme {
     :root {
       --doxtr-header-h: 4rem;
       --doxtr-measure: 78ch;
     }

     .doxtr-announcement {
       background-color: var(--dd-primary);
       color: var(--dd-on-primary, var(--dd-bg));
     }

     .doxtr-header {
       border-bottom: 2px solid color-mix(in oklab, var(--dd-primary) 30%, var(--dd-border));
       background-color: color-mix(in oklab, var(--dd-bg) 92%, var(--dd-surface));
     }

     .doxtr-sidebar-left {
       background-color: var(--dd-surface);
       border-right: 1px solid var(--dd-border);
     }

     .doxtr-nav a[aria-current="page"] {
       color: var(--dd-primary);
       background-color: color-mix(in oklab, var(--dd-primary) 12%, var(--dd-surface));
       border-left: 3px solid var(--dd-accent);
     }
   }

Drop-In ``doxtr_html_layout_user`` Overrides
============================================

When you name your extension ``doxtr_html_layout_user`` (or set
``doxtr_html_layout = "my_custom_html"`` in :file:`conf.py`),
``doxtr-theme-core`` prioritizes it over the default HTML layout
while still supplying Aubergine, Solarized, or custom brand tokens:

.. code-block:: python

   extensions = ["doxtr_theme_solarized", "doxtr_html_layout_user"]
   html_theme = "doxtr_user"
