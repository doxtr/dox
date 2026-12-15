.. _xlink-browser-uninstall:

************************************
Uninstalling the Browser Extension
************************************

Removing the browser extension and its local or container companion leaves all
of your ``.xlink`` files, ``to-classify.txt``, ``xlink-taxonomy.yaml``, and Git
directories completely intact.

1. Remove the Extension from Your Browser
=========================================

- **Chrome / Brave / Edge / Vivaldi / Chromium**: Open ``chrome://extensions``
  (or the browser equivalent) and click **Remove** on **Doxtr XLink**.
- **Firefox**: Open ``about:addons`` (or ``about:debugging`` for temporary
  loads) and remove **Doxtr XLink**.

2. Run the One-Step Uninstaller
===============================

Removes all browser Native Messaging manifests, External Extension store
pointers/registry keys, container or local launcher scripts, the isolated Python
venv (including any bootstrapped ``uv`` / Python 3.12 runtime), and extracted
extension copies:

.. code-block:: bash

   # macOS / Linux (add --purge-config to also remove config.json and host logs)
   ./uninstall.sh --purge-config

.. code-block:: powershell

   # Windows PowerShell
   .\uninstall.ps1 -PurgeConfig

If you installed ``doxtr-xlink-host`` manually via ``pip`` instead of the
bundled installer:

.. code-block:: bash

   doxtr-xlink-host uninstall --purge-config
   pip uninstall doxtr-xlink-host

3. Optional Cleanup
===================

- If you used ``container/compose.yml``, stop the container with
  ``docker compose -f container/compose.yml down``.
- After removing the browser extension in Step 1, you can delete the
  ``XLinks`` folder from your Bookmarks Bar if you no longer want it there.
- Review ``<workspace>/.xlink-trash/`` if Safe Trash archived deleted folders.
