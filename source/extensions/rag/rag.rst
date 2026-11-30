*********
doxtr-rag
*********

``doxtr-rag`` is a multi-tenant, **fail-closed** Sphinx RAG (retrieval-augmented
generation) extension for Doxtr. It harvests documentation chunks, mounted files,
and permission-checked ``xlink`` targets into two physically isolated ChromaDB
stores:

- ``SHARED_ORG``: Organization-wide knowledge approved for shared retrieval.
- ``LOCAL_PRIVATE``: Default isolated store for anything ambiguous, local, or
  restricted. There is no code path that promotes unresolved sources to
  ``SHARED_ORG``.

Key Capabilities
================

- **AST-aware Sphinx chunking**: Splits documents along headings with full
  breadcrumb metadata and resolved ``:ref:``/``:doc:``/``:term:`` links.
- **Multi-format extractors**: Parses Markdown, reStructuredText, Org, HTML,
  XML, CSV/TSV, PDF, Office files (``.docx``, ``.xlsx``, ``.pptx``, ``.odt``),
  and diagram labels from ``.drawio``, PlantUML (``.puml``), and D2 (``.d2``).
  Custom extractors register cleanly via ``doxtr_rag.extractors.register(ext)``.
- **Pinned embedding parity**: Uses local ``bge-m3`` (1024-dim) ONNX weights
  (pre-installed in ``doxtr/reactor`` at ``/opt/models/bge-m3`` or downloaded
  via ``doxtr-rag fetch-weights``).
- **Parallel-safe builds**: Safe under ``sphinx-build -j N``; indexing runs
  incrementally via SQLite SHA-256 caching on ``build-finished``.

Enable in ``conf.py``
=====================

.. code-block:: python

   extensions = [
       "doxtr_rag",
   ]

   rag_shared_store_mode = "http"
   rag_shared_store_uri = "http://localhost:8787"
   rag_local_store_mode = "embedded"
   rag_local_store_path = ".doxtr/chroma"
   rag_max_chunk_chars = 2000
   rag_chunk_overlap_chars = 300

Configuration Reference
=======================

.. list-table:: Core ``doxtr_rag`` Config Options
   :header-rows: 1
   :widths: 30 20 50

   * - Key
     - Default
     - Purpose
   * - ``rag_shared_store_uri``
     - ``None``
     - URI or path for the ``SHARED_ORG`` ChromaDB store.
   * - ``rag_local_store_path``
     - ``.doxtr/chroma``
     - Embedded path for the ``LOCAL_PRIVATE`` store.
   * - ``rag_external_mounts``
     - ``[]``
     - Extra directory/file mounts (``{"path": ..., "scope": ...}``).
   * - ``rag_cache_db``
     - ``.doxtr/cache.db``
     - SQLite incremental hash cache database.
   * - ``rag_audit_log_path``
     - ``.doxtr/security_audit.jsonl``
     - Append-only security classification audit log.
   * - ``rag_embedding_provider``
     - ``bge-m3``
     - Pinned dense embedding model identifier.
   * - ``rag_max_chunk_chars``
     - ``2000``
     - Maximum characters per indexed chunk before split.
   * - ``rag_chunk_overlap_chars``
     - ``300``
     - Overlap carried across split sub-chunks.
