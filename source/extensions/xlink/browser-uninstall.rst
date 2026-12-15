.. _xlink-browser-uninstall:

************************************
Uninstalling the Browser Extension
************************************

Removing the browser extension and its local companion leaves all of your
``.xlink`` files, ``to-classify.txt``, ``xlink-taxonomy.yaml``, and Git
directories completely intact.

1. Remove the Extension from Your Browser
=========================================

- **Chrome / Brave / Edge / Vivaldi / Chromium**: Open ``chrome://extensions``
  (or the browser equivalent) and click **Remove** on **Doxtr XLink**.
- **Firefox**: Open ``about:addons`` (or ``about:debugging`` for temporary
  loads) and remove **Doxtr XLink**.

2. Unregister & Uninstall ``doxtr-xlink-host``
==============================================

.. code-block:: bash

   # Remove browser Native Messaging manifests, registry entries, and launcher script
   doxtr-xlink-host uninstall --purge-config

   # Uninstall the Python package
   pip uninstall doxtr-xlink-host

To unregister only specific browsers, pass ``--browsers brave,firefox``.

3. Optional Local Cleanup
=========================

- After removing the browser extension in Step 1, you can delete the
  ``XLinks`` folder from your Bookmarks Bar if you no longer want it there.
- Optionally remove companion log files from
  ``~/.local/state/doxtr-xlink-host/`` (Linux/macOS) or
  ``%LOCALAPPDATA%\doxtr-xlink-host\logs\`` (Windows), and review
  ``<workspace>/.xlink-trash/`` if Safe Trash archived deleted folders.
