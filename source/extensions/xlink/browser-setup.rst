.. _xlink-browser-setup:

*************************************
Setting Up the Browser Extension
*************************************

Run the smart cross-platform installer (``install.sh`` on macOS/Linux,
``install.ps1`` on Windows) to probe your machine for running **VS Code Dev
Containers**, running ``doxtr/reactor`` containers, **Podman/Docker**,
**``uv``**, and **Python 3.10+**, ask which detected runtime you prefer, and
automatically provision any missing dependencies into user space (no ``sudo``
or administrator rights needed).

Local Chromium builds use deterministic Extension ID
``jfijnbjlnnbgkcfaegpofhelmgecomkp`` and Firefox uses ``xlink@doxtr.dev``, so no
manual ID copy/paste is needed in either setup option.

Option 1: Container Mode (VS Code ``.devcontainer`` or Podman / Docker)
=======================================================================

In Container Mode, ``doxtr-xlink-host`` runs inside your ``doxtr/reactor``
container and communicates with your host browser over standard input/output —
**zero Python installation is required on your host machine**.

VS Code Dev Container (``doxtr/reactor`` ``.devcontainer``)
-----------------------------------------------------------

If you already open your documentation repository inside a **VS Code
``.devcontainer``** running ``doxtr/reactor``:

1. Add ``DOXTR_XLINK_CONTAINER_MODE``, ``DOXTR_XLINK_WORKSPACE_DEFAULT``, and
   ``postCreateCommand`` to your repository's ``.devcontainer/devcontainer.json``
   (a full template is provided in ``container/devcontainer.example.json``):

   .. code-block:: json

      {
        "name": "Doxtr Documentation & XLink Companion",
        "image": "docker.io/doxtr/reactor:0.1.28",
        "forwardPorts": [8018],
        "containerEnv": {
          "HTTP_SERVER_PORT": "8018",
          "TZ": "Europe/Berlin",
          "DOXTR_XLINK_CONTAINER_MODE": "1",
          "DOXTR_XLINK_WORKSPACE_DEFAULT": "/workspaces/docs/source/xlinks"
        },
        "postCreateCommand": "pip install --no-cache-dir doxtr-xlink-host",
        "workspaceMount": "source=${localWorkspaceFolder},target=/workspaces/docs,type=bind",
        "workspaceFolder": "/workspaces/docs"
      }

2. With your workspace open in VS Code, run the installer on your **host**:

   .. code-block:: bash

      # macOS / Linux (interactive: detects running Dev Container & asks to attach,
      # or specify --devcontainer-folder directly so the binding survives rebuilds)
      ./install.sh
      ./install.sh --mode container --devcontainer-folder ~/git/my-docs

   .. code-block:: powershell

      # Windows PowerShell
      .\install.ps1
      .\install.ps1 -Mode container -DevcontainerFolder C:\repos\my-docs

   If ``doxtr-xlink-host`` is missing inside the running Dev Container, the
   installer offers to copy the bundled wheel and install it into ``/opt/venv``
   right away, and wires browsers to match the container by its
   ``devcontainer.local_folder`` label across future rebuilds.

Standalone Podman / Docker (``exec -i`` or Ephemeral ``run --rm -i``)
---------------------------------------------------------------------

For standalone Podman or Docker workflows outside VS Code:

.. code-block:: bash

   # Optional: start the bundled compose service with your .xlink directory mounted
   XLINK_WORKSPACE=~/git/my-docs/source/xlinks docker compose -f container/compose.yml up -d --build

   # Attach desktop browsers to an already-running doxtr/reactor container
   ./install.sh --mode container --runtime podman --container-strategy exec

   # Or start an ephemeral --rm -i container on demand (auto-builds derived image if needed)
   ./install.sh --mode container --runtime podman --container-strategy run --image doxtr/reactor:0.1.28 --workspace ~/git/my-docs/source/xlinks

.. code-block:: powershell

   # Windows PowerShell equivalents
   .\install.ps1 -Mode container -Runtime podman -ContainerStrategy exec
   .\install.ps1 -Mode container -Runtime podman -ContainerStrategy run -Image doxtr/reactor:0.1.28 -Workspace C:\repos\my-docs\source\xlinks

In **Extension Settings -> 1. Workspace & Setup**, the status badge displays
``Connected (v0.1.0 • Container)``, ``DOXTR_XLINK_WORKSPACE_DEFAULT`` auto-selects
the mounted directory, and clicking **Browse Folder...** opens the built-in
**Container / Directory Browser** inside your browser.

Option 2: Smart One-Step Bundled Installer & Browser Stores
===========================================================

Download and extract the single release archive
(``doxtr-xlink-installer-<version>-unix.tar.gz`` on macOS/Linux or
``doxtr-xlink-installer-<version>-windows.zip`` on Windows) and run:

.. code-block:: bash

   # Interactive smart setup (detects Dev Containers, Podman/Docker, uv, Python 3.10+,
   # asks which runtime to reuse, or installs isolated Python 3.12 + dependencies cleanly)
   ./install.sh

   # Non-interactive standalone setup (isolated venv + deterministic ID + prebuilt extensions)
   ./install.sh --mode standalone --yes --workspace ~/docs/source/xlinks

.. code-block:: powershell

   # Windows PowerShell
   .\install.ps1
   .\install.ps1 -Mode standalone -Yes -Workspace C:\path\to\xlinks

If no compatible host Python (3.10+) or ``venv`` tool is installed, the
installer confirms and provisions an isolated ``uv`` binary plus a private
**Python 3.12** runtime inside the extension install directory (zero ``sudo`` or
system Python changes; use ``--no-install-deps`` to opt out).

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
- Chromium Store External Extensions: ``~/.config/<browser>/External Extensions/<STORE_ID>.json``
- Firefox: ``~/.mozilla/native-messaging-hosts/com.doxtr.xlink_host.json``

**Windows**:

- Manifest JSON files: ``%LOCALAPPDATA%\doxtr-xlink-host\manifests\``
- Chromium Native Messaging Registry: ``HKCU\Software\<Vendor>\<Browser>\NativeMessagingHosts\com.doxtr.xlink_host``
- Chromium Store Registry: ``HKCU\Software\<Vendor>\<Browser>\Extensions\<STORE_ID>``
- Firefox Native Messaging Registry: ``HKCU\Software\Mozilla\NativeMessagingHosts\com.doxtr.xlink_host``
