**********
doxtr-hugo
**********

``doxtr-hugo`` is a `Sphinx <https://www.sphinx-doc.org/>`_ builder that turns a
Sphinx documentation source into content for the
`Hugo <https://gohugo.io/>`_ static site generator. Author your documentation in
reStructuredText/Sphinx and deploy the result as a Hugo site.

The extension registers a ``hugo`` builder (``sphinx-build -b hugo``) that walks
the resolved doctree and emits:

- one CommonMark/Goldmark Markdown file per document, with front matter;
- diagrams and figures pre-rendered to static images (SVG preferred, PNG
  fallback);
- a minimal, self-contained Hugo site skeleton (``hugo.toml`` + ``layouts/``).

Only formats Hugo renders natively are emitted, so **no Hugo modules, render-hook
JavaScript, or the Hugo asset pipeline are required** on the consumer side.

.. toctree::
   :maxdepth: 2

   getting-started
   authoring-rst
   configuration
   diagrams-and-math
   previewing
