*******************************************
Creating a PDF / LuaLaTeX Layout Theme Core
*******************************************

A **PDF format layout** (such as ``doxtr-pdf-layout-atlas`` or a
custom ``doxtr-pdf-layout-user``) controls LuaLaTeX document geometry, heading
ornamentation, ``tcolorbox`` box framing, title-page composition, and part
divider rendering — **without** hardcoding brand colors or fonts. Instead, it
populates ``doxtr_theme_defaults`` with ``dd:`` expressions and ships Jinja2
LaTeX templates (``.tex_t``) via ``doxtr_theme_style_paths``.

Package Layout
==============

.. code-block:: text

   doxtr-pdf-layout-blueprint/
   ├── pyproject.toml
   └── doxtr_pdf_layout_blueprint/
       ├── __init__.py
       └── latex_styles/
           ├── admonition/
           │   └── default.tex_t
           ├── container/
           │   └── default.tex_t
           ├── container_title_style/
           │   └── classic.tex_t
           ├── code/
           │   └── default.tex_t
           └── title_page/
               └── default.tex_t

Ensure :file:`pyproject.toml` includes ``*.tex_t`` and
``latex_styles/**/*.tex_t`` in ``package-data`` and depends on
``doxtr-theme-core`` and ``doxtr-pdf-layout-core``.

How ``doxtr-pdf-layout-core`` Resolves ``.tex_t`` Templates
==========================================================

``doxtr_pdf_layout_core.templates.resolve_template`` searches in strict order:

1. Custom per-type path (``doxtr_<type>_path`` in user config / theme defaults).
2. End-user project's ``latex_styles/<type>/<style>.tex_t`` or root ``<style>.tex_t``.
3. Theme paths registered in ``config.doxtr_theme_style_paths`` (in list order).
4. Built-in core fallback in ``doxtr_pdf_layout_core/latex_styles/<type>/``.
5. Core Python string fallback in ``core_fallbacks.py``.

Supported directories in ``STYLE_TYPES`` are ``admonition``, ``code``,
``container``, ``container_title_style``, ``contents``, ``draft``, ``figure``,
``highlights``, ``need``, ``sidebar``, ``table``, ``title_page``, ``todo``,
``topic``, and ``url_break``.

Jinja2 Delimiters & Variables
-----------------------------

To avoid colliding with LaTeX curly braces and comments, ``.tex_t`` templates
use **``<% ... %>``** for Jinja statements and **``<< ... >>``** for
expressions:

.. code-block:: tex
   :caption: latex_styles/admonition/default.tex_t — Rounded accent bar box

   \newtcolorbox{ddadmonbox@<< admon_style_name >>}[2]{
       enhanced, breakable, parbox=false,
       arc=3pt,
       before skip=\csname ddadmon@#1@beforeskip\endcsname,
       after skip=\csname ddadmon@#1@afterskip\endcsname,
       fonttitle=\csname ddadmon@#1@titlefont\endcsname,
       coltitle=ddadmon@#1@titlefg,
       colbacktitle=ddadmon@#1@titlebg,
       colback=ddadmon@#1@contentbg,
       code={\ifodd\value{tcblayer}\else \tcbset{colback=ddadmon@#1@contentbgnested}\fi},
       coltext=ddadmon@#1@contentfg,
       fontupper=\csname ddadmon@#1@contentfont\endcsname,
       boxrule=0pt, leftrule=3pt,
       colframe=ddadmon@#1@titlebg,
       title={#2}
   }

Notice how the template references symbolic LaTeX colors
(``ddadmon@#1@titlebg``, ``ddadmon@#1@contentbg``, etc.) and font macros
computed automatically by ``doxtr-pdf-layout-core`` from your ``dd:`` expressions
and active ``ThemeSpec``.

Custom Title Page & The Page Background Contract
------------------------------------------------

When creating a custom ``latex_styles/title_page/default.tex_t``, preserve two
rules so light and dark builds render identically and reliably:

1. **Dark-mode & non-white page restoration**: If your title page uses
   ``\pagecolor{titlepagecolor}``, restore ``\pagecolor{ddpagebackground}``
   whenever ``doxtr_emit_pagecolor`` is true so dark mode never reverts to
   white on page 2:

   .. code-block:: tex

      <% if doxtr_title_page_color %>
      \definecolor{titlepagecolor}{rgb}{<< doxtr_title_page_color >>}
      <% endif %>
      <% if doxtr_title_page_background_image %>
      \begin{tikzpicture}[remember picture, overlay]
        \node[inner sep=0pt, anchor=center] at (current page.center)
          {\includegraphics[width=\paperwidth,height=\paperheight]{<< doxtr_title_page_background_image >>}};
        <% if doxtr_title_page_color %>
        \fill[titlepagecolor, opacity=<< doxtr_title_page_color_opacity >>]
          (current page.south west) rectangle (current page.north east);
        <% endif %>
      \end{tikzpicture}%
      <% elif doxtr_title_page_color %>
      \pagecolor{titlepagecolor}%
      <% if doxtr_emit_pagecolor %>
      \AddToHookNext{shipout/after}{\pagecolor{ddpagebackground}}%
      <% else %>
      \AddToHookNext{shipout/after}{\nopagecolor}%
      <% endif %>
      <% endif %>

2. **Subtitle scoping**: Wrap ``\@title`` inside a ``\begingroup ... \endgroup``
   around ``\orig@sphinxmaketitle`` so injected subtitles do not leak into
   PDF metadata or running headers.

Priority Chain & Brand-Neutral ``__init__.py``
==============================================

``doxtr-theme-core`` applies brand palettes/fonts on Sphinx ``config-inited`` at
**priority 800**, and ``doxtr-pdf-layout-core`` merges and resolves everything
at **priority 900**. Your PDF layout theme extension MUST connect at **priority
850** (between 800 and 900) and merge its structural defaults **underneath**
existing ``config.doxtr_theme_defaults`` using ``deep_update`` so foreign
brands (e.g. Solarized) and user ``conf.py`` overrides both win:

.. code-block:: python
   :caption: doxtr_pdf_layout_blueprint/__init__.py

   from pathlib import Path
   from typing import Any

   from doxtr_theme_core import (
       deep_update,
       get_active_theme,
       register_layout,
   )

   __version__ = "0.1.0"
   register_layout("pdf", "blueprint", "doxtr_pdf_layout_blueprint")


   def _build_structural_defaults(active_spec: Any) -> dict[str, Any]:
       fonts = getattr(active_spec, "fonts", None)
       sans = getattr(fonts, "sans_font", None) or "Montserrat"
       mono = getattr(fonts, "mono_font", None) or "FiraCode Nerd Font"
       heading_fonts = getattr(fonts, "heading_fonts", {}) or {}
       chapter_font = heading_fonts.get("chapter") or sans

       return {
           "title_page": {
               "template": "default",
               "page_color": "dd:primary:darken:35",
               "title_font": chapter_font,
               "title_color": "dd:this:page_color:contrast:fg:page",
               "subtitle_font": sans,
               "subtitle_color": "dd:accent",
           },
           "headings": {
               "align": "alternate",
               "numbers_in_margin": True,
               "chapter": {
                   "font": chapter_font,
                   "size": r"\fontsize{24pt}{30pt}\selectfont",
                   "color": "dd:primary",
                   "number_line": True,
                   "line_height": "6cm",
                   "line_color": "dd:accent",
               },
           },
           "admonitions": {
               "generic": {
                   "style": "default",
                   "title_background_color": "dd:primary",
                   "title_font_color": "dd:primary:contrast:fg:page",
                   "title_font": sans,
                   "content_background_color": "dd:surface",
                   "content_background_color_nested": "dd:surface_alt",
                   "content_font_color": "dd:text",
                   "before_skip": "1.8em plus 0.4em minus 0.4em",
                   "after_skip": "1.4em plus 0.4em minus 0.4em",
               },
           },
           "code": {
               "generic": {
                   "border_width": "0.8pt",
                   "title_background_color": "dd:surface_alt",
                   "title_font_color": "dd:accent",
                   "content_background_color": "dd:surface",
                   "content_font_color": "dd:text",
                   "content_font": mono,
                   "border_color": "dd:primary",
               },
           },
       }


   def _on_config_inited(app: Any, config: Any) -> None:
       active = get_active_theme(config)

       # Prepend our latex_styles directory so our .tex_t templates take priority over -core
       style_dir = str((Path(__file__).parent / "latex_styles").resolve())
       paths = list(getattr(config, "doxtr_theme_style_paths", []) or [])
       if style_dir not in paths:
           config.doxtr_theme_style_paths = [style_dir, *paths]

       # Foreign brand pdf_defaults & user settings win over our structural defaults
       existing = dict(getattr(config, "doxtr_theme_defaults", {}) or {})
       config.doxtr_theme_defaults = deep_update(_build_structural_defaults(active), existing)


   def setup(app: Any) -> dict[str, Any]:
       app.setup_extension("doxtr_theme_core")
       app.setup_extension("doxtr_pdf_layout_core")
       app.connect("config-inited", _on_config_inited, priority=850)
       return {"version": __version__, "parallel_read_safe": True, "parallel_write_safe": True}

By dynamically pulling ``sans``, ``mono``, and ``heading_fonts`` from
``get_active_theme(config)`` and delegating every color to ``dd:`` tokens,
pairing ``extensions = ["doxtr_theme_solarized", "doxtr_pdf_layout_blueprint"]``
immediately renders your custom LaTeX box layout in Solarized Light & Dark with
IBM Plex typography!
