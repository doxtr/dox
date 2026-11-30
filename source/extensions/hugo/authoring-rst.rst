Authoring reStructuredText for Hugo
===================================

doxtr-hugo turns your reStructuredText/Sphinx source into Hugo-ready
CommonMark/Goldmark Markdown. This page explains which RST constructs the
``hugo`` builder renders into the output, and — just as importantly — which
constructs are **build-time only** and are deliberately dropped so they never
appear on the rendered page.

If a construct you use is not listed here, see
:ref:`unmapped-constructs` below for what happens.

What gets rendered
------------------

The builder translates the resolved doctree, so the same source you already
build for HTML or PDF produces the Hugo site. The following authored constructs
are emitted into the Markdown body:

- Section headings (mapped to ATX ``#`` headings; the page's leading top-level
  title is carried by the ``title`` front matter — see
  ``doxtr_hugo_title_heading`` in :doc:`configuration`).
- Paragraphs and inline markup — ``*emphasis*``, ``**strong**``, and
  ``\`\`inline literal\`\``.
- Bullet and enumerated lists (including nested), line blocks, block quotes,
  definition lists, and field lists.
- Literal / ``.. code-block::`` blocks, emitted as fenced Goldmark code blocks
  with a language hint.
- Tables, images and figures, admonitions, and cross-references
  (``:doc:``/``:ref:``).
- ``.. rubric::``, containers, topics, sidebars, epigraphs, and pull-quotes.

See the README "Features" list and :doc:`diagrams-and-math` for the full
rendered surface.

.. _invisible-nodes:

What is dropped from the output
-------------------------------

Some reStructuredText constructs exist only to help Sphinx build your
documentation. They carry no content that belongs on the rendered page, so the
``hugo`` builder strips them entirely — **their text never leaks into the
Markdown output**. This lets you keep editorial notes, TODO markers for
yourself, and substitution machinery in your ``.rst`` sources and trust that
readers of the Hugo site will never see them.

The following node types are suppressed in full (the construct *and* any text it
contains):

- **RST comments** (``.. a comment``) — editorial notes to yourself or your
  team.
- **Substitution definitions** (``.. |name| replace:: ...``) — the *definition*
  is build-time only; the resolved substitution still appears wherever you
  *use* ``|name|``.
- **docutils system messages** — parser diagnostics (for example, a malformed
  directive warning). These are reporter output, not authored content.
- **``.. meta::`` directives** — HTML ``<meta>`` metadata, which has no page
  body.
- **Transform ``pending`` placeholders** — internal plumbing staged by other
  Sphinx transforms.

This matches the behaviour of the standard docutils/Sphinx HTML writer: a
comment you write for HTML does not show up there either.

.. note::

   This is a change in behaviour. In earlier builds the comment body (and
   substitution-definition text) could leak into the rendered page. It is now
   suppressed, so ``.. comment`` blocks are safe to leave in your sources.

Comments
~~~~~~~~

Any block that begins with ``..`` and is **not** a recognised directive or
target is an RST comment. Write a one-line comment, or an indented block
comment, and none of it reaches the output:

.. code-block:: rst

   .. This is a single-line comment. It will NOT appear on the page.

   .. This is a block comment.
      Every indented line below the ``..`` marker is part of the comment,
      so none of this text is rendered either.

   This paragraph, by contrast, *is* rendered.

The rendered Hugo page from the snippet above contains only the final
paragraph ("This paragraph, by contrast, *is* rendered."). The two comment
blocks produce no output at all.

A common real-world use is leaving a reminder or disabling a block without
deleting it:

.. code-block:: rst

   .. TODO: rewrite this section before the 1.0 release.

   .. The directive below is temporarily disabled by indenting it under a
      comment marker, so it is parsed as comment text and not executed:

      .. note::
         This note is commented out and will not render.

Because the ``.. note::`` above is indented under the ``..`` comment marker, it
is treated as comment text — the admonition is **not** emitted.

Substitution definitions vs. usage
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A substitution *definition* tells Sphinx what a ``|name|`` reference should
expand to. The definition itself is invisible; only the expanded *usage*
appears in the output:

.. code-block:: rst

   .. |project| replace:: doxtr-hugo
   .. |release| replace:: 0.1.0

   Welcome to |project| |release|.

The definition lines (``.. |project| replace:: ...`` and
``.. |release| replace:: ...``) render nothing. The final paragraph renders as:

.. code-block:: text

   Welcome to doxtr-hugo 0.1.0.

The same holds for the built-in date/time substitutions:

.. code-block:: rst

   .. |today| and |release| are substituted at build time.

Only the substituted values appear; there is no stray definition text.

system_message, meta, and pending
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You rarely write these directly, but they can appear in the doctree:

- A **``system_message``** is produced when docutils reports a problem (for
  example a reference it could not resolve). The builder drops the message node
  so the diagnostic never renders as page content — check your
  ``sphinx-build`` log for the warning instead.
- A **``.. meta::``** directive adds HTML metadata and has no visible body:

  .. code-block:: rst

     .. meta::
        :description: A Sphinx-to-Hugo builder.
        :keywords: sphinx, hugo, restructuredtext

  This produces no output in the Markdown body.
- A **``pending``** node is an internal placeholder staged by a Sphinx
  transform; it is dropped along with any children it is holding.

.. _unmapped-constructs:

Constructs the builder does not map
-----------------------------------

The two cases above are different:

1. **Deliberately dropped** (this page): comments, substitution definitions,
   system messages, ``meta``, and ``pending`` are *invisible by design*. They
   are suppressed silently and that is the correct, expected result.
2. **Not yet mapped**: if you use a construct the translator has no handler for
   (often from a third-party Sphinx extension), the build does **not** crash.
   The construct's container markup is dropped but its **text children are
   still rendered**, so no textual content is silently lost, and a single
   Sphinx warning is logged per unmapped node *type*:

   .. code-block:: text

      doxtr_hugo: no Markdown handler for node type 'X'; its container markup
      is dropped (text children are kept). Add a visit_X/depart_X handler to
      the translator to render it.

   If a given unmapped construct is intentionally dropped in your project, you
   can mute that warning with Sphinx's ``suppress_warnings`` using the
   ``doxtr_hugo.unmapped_node`` category.

The distinction matters: an invisible node (case 1) producing no output is
intended; an unmapped node (case 2) losing its container markup is a gap you
may want to close by adding a translator handler.
