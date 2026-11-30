Safe queries, custom functions, and tag filters
***********************************************

Restricted AST queries & expressions
====================================

``doxtr_data_core.query`` parses expressions using Python's ``ast.parse(..., mode="eval")``
and executes them with an explicit node-type allowlist — **never** calling
``eval()`` or exposing ``__builtins__``, attribute access (``obj.attr``),
subscripts (``obj[0]``), lambdas, comprehensions, or imports.

Registering custom functions
============================

Expose custom Python helpers globally to ``:query:``, ``:compute:``, and
``:formulas:`` via ``doxtr_query_functions`` in :file:`conf.py`.  Use
dotted import strings (``"module:callable"`` or ``"module.callable"``) so
Sphinx can pickle the configuration cleanly without warnings:

.. code-block:: python

   doxtr_query_functions = {
       "ceil": "math.ceil",
       "risk_tier": "my_helpers.scoring:risk_tier",
   }

Boolean tag & keyword filtering
===============================

``doxtr_data_core.tags`` provides both ``doxtr-xlink`` compatible nested tag
trees and a standalone boolean filter parser supporting negation:

- Negation: ``!deprecated``, ``not deprecated``, ``!(wip or draft)``
- Conjunction / disjunction: ``and`` / ``&`` / ``&&``, ``or`` / ``|`` / ``||``
- Grouping: ``(platform or ops) and !deprecated``
- Quoted phrases, globs (``dev-*``), and regex literals (``/^v2\./i``)

Shared tag allow-lists
======================

Configure project-wide allowed tags and regex patterns in :file:`conf.py`:

.. code-block:: python

   doxtr_allowed_tags = {
       "platform": ("Platform", "Core platform services"),
       "security": ("Security", "Security and compliance work"),
   }

   doxtr_allowed_tag_patterns = {
       r"pi-\d{2}-\d{2}": ("Program Increment", "PI identifier tag"),
   }
