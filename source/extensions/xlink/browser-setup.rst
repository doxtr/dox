.. _xlink-browser-setup:

*************************************
Setting Up the Browser Extension
*************************************

Choose **Option 1** if you already use Podman or Docker with ``doxtr/reactor``
to build documentation, or **Option 2** if you prefer a standalone one-step
installer. Local Chromium builds use deterministic Extension ID
``jfijnbjlnnbgkcfaegpofhelmgecomkp`` and Firefox uses ``xlink@doxtr.dev``, so no
manual ID copy/paste is needed.

Option 1: Container Mode (Podman / Docker + ``doxtr/reactor``)
==============================================================

In Container Mode, ``doxtr-xlink-host`` runs inside your ``doxtr/reactor``
container and communicates with your host browser over standard input/output —
**zero Python installation is required on your host machine**.

Attach to a Running ``doxtr/reactor`` Container (``exec -i``)
-------------------------------------------------------------

1. Install ``doxtr-xlink-host`` inside your running ``doxtr/reactor`` container
   (or build from the included ``container/Dockerfile`` & ``container/compose.yml``):

   .. code-block:: bash

      # Example using container/compose.yml
      XLINK_WORKSPACE=~/git/my-docs/source/xlinks docker compose -f container/compose.yml up -d --build

      # Or inside an already-running container
      podman exec -u 0 <container-name> pip install doxtr-xlink-host

2. Register all desktop browsers to pipe Native Messaging into the container:

   .. code-block:: bash

      # macOS / Linux (auto-discovers running doxtr/reactor container; use --runtime docker for Docker)
      ./installers/install-unix.sh --mode container --runtime podman --container-strategy exec

   .. code-block:: powershell

      # Windows PowerShell
      .\installers\install-windows.ps1 -Mode container -Runtime podman -ContainerStrategy exec

Launch On-Demand Ephemeral ``doxtr/reactor`` Containers (``run --rm -i``)
-------------------------------------------------------------------------

If you do not keep a container running, let the browser start a clean
``doxtr/reactor`` container on demand with your local folder mounted:

.. code-block:: bash

   # macOS / Linux
   ./installers/install-unix.sh \
     --mode container \
     --runtime podman \
     --container-strategy run \
     --image doxtr/reactor:0.1.27 \
     --workspace ~/git/my-docs/source/xlinks

.. code-block:: powershell

   # Windows PowerShell
   .\installers\install-windows.ps1 `
     -Mode container `
     -Runtime podman `
     -ContainerStrategy run `
     -Image doxtr/reactor:0.1.27 `
     -Workspace C:\repos\my-docs\source\xlinks

In **Extension Settings -> 1. Workspace & Setup**, the status badge displays
``Connected (v0.1.0 • Container)``, ``DOXTR_XLINK_WORKSPACE_DEFAULT`` auto-selects
``/workspace`` in ``run`` mode, and clicking **Browse Folder...** opens the
built-in **Container / Directory Browser** inside your browser.

Option 2: One-Step Bundled Installer & Browser Stores
=====================================================

Download and extract the single release archive
(``doxtr-xlink-installer-<version>-unix.tar.gz`` on macOS/Linux or
``doxtr-xlink-installer-<version>-windows.zip`` on Windows) and run one command:

.. code-block:: bash

   # macOS / Linux (isolated venv + deterministic ID + prebuilt extensions)
   ./install.sh --mode standalone --workspace ~/docs/source/xlinks

.. code-block:: powershell

   # Windows PowerShell
   .\install.ps1 -Mode standalone -Workspace C:\path\to\xlinks

Installing the Extension into Your Browser
------------------------------------------

- **Browser Extension Stores (Chrome Web Store / Edge Add-ons / Firefox AMO)**:
  When store IDs are published in ``store-config.json`` or passed with
  ``--store-chrome-id <STORE_ID>``, the installer automatically writes per-user
  **External Extension** pointers (``external_update_url`` / Windows HKCU
  keys) so Chrome, Brave, and Edge offer one-click store installation.
- **Bundled Unpacked Load (No Store Account Needed)**:

  - **Chrome / Brave / Edge / Vivaldi / Chromium**: Open ``chrome://extensions``,
    enable **Developer mode**, click **Load unpacked**, and pick the printed
    ``extension/chromium`` directory (it automatically gets ID
    ``jfijnbjlnnbgkcfaegpofhelmgecomkp``).
  - **Mozilla Firefox (121+)**: Install from AMO or open
    ``about:debugging#/runtime/this-firefox`` -> **Load Temporary Add-on...**
    and pick the printed ``extension/firefox/manifest.json``.

Where Native Host Manifests Are Stored
--------------------------------------

**macOS**:

- Chromium Native Messaging: ``~/Library/Application Support/<Browser>/NativeMessagingHosts/com.doxtr.xlink_host.json``
- Chromium External Extensions: ``~/Library/Application Support/<Browser>/External Extensions/<STORE_ID>.json``
- Firefox: ``~/Library/Application Support/Mozilla/NativeMessagingHosts/com.doxtr.xlink_host.json``

**Linux**:

- Chromium Native Messaging: ``~/.config/<browser>/NativeMessagingHosts/com.doxtr.xlink_host.json``
- Chromium External Extensions: ``~/.config/<browser>/External Extensions/<STORE_ID>.json``
- Firefox: ``~/.mozilla/native-messaging-hosts/com.doxtr.xlink_host.json``

**Windows**:

- Manifest JSON files: ``%LOCALAPPDATA%\doxtr-xlink-host\manifests\``
- Chromium Native Messaging Registry: ``HKCU\Software\<Vendor>\<Browser>\NativeMessagingHosts\com.doxtr.xlink_host``
- Chromium Store Registry: ``HKCU\Software\<Vendor>\<Browser>\Extensions\<STORE_ID>``
- Firefox Native Messaging Registry: ``HKCU\Software\Mozilla\NativeMessagingHosts\com.doxtr.xlink_host``
