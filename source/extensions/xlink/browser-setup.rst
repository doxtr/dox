.. _xlink-browser-setup:

*************************************
Setting Up the Browser Extension
*************************************

Prerequisites
=============

- **Python 3.10+** for the local companion ``doxtr-xlink-host``
- **Node.js 20+** and **npm** if building from source
- Desktop browser: **Chrome**, **Brave**, **Edge**, **Vivaldi**, **Chromium**,
  **Arc**, or **Mozilla Firefox 121+** on macOS, Linux, or Windows

1. Build & Load the Extension
=============================

From the ``doxtr-xlink-extension`` repository:

.. code-block:: bash

   cd extension
   npm install
   npm run build

- **Chrome / Brave / Edge / Vivaldi / Chromium**:

  1. Open ``chrome://extensions`` (or ``brave://extensions``, ``edge://extensions``).
  2. Enable **Developer mode**.
  3. Click **Load unpacked** and choose ``extension/dist/chromium/``.
  4. Copy the displayed 32-character **Extension ID**.

- **Mozilla Firefox (121+)**:

  1. Open ``about:debugging#/runtime/this-firefox``.
  2. Click **Load Temporary Add-on...** and select ``extension/dist/firefox/manifest.json``.
  3. Firefox automatically uses the add-on ID ``xlink@doxtr.dev``.

2. Install & Register ``doxtr-xlink-host``
==========================================

.. code-block:: bash

   pip install -e ./host

   # Register Chromium browsers (pass --chrome-id once per unpacked ID) + Firefox:
   doxtr-xlink-host install --chrome-id <YOUR_32_CHAR_EXTENSION_ID>

   # Or register Firefox only:
   doxtr-xlink-host install --browsers firefox

   # Verify manifests, launcher wrapper, and Python path:
   doxtr-xlink-host doctor

3. Select Your Local ``.xlink`` Folder
======================================

1. Open the **Doxtr XLink** extension popup and click **Settings** (or open
   Options directly).
2. Under **1. Workspace & Setup**, click **Browse Folder...** (opens the native
   OS directory chooser) or paste any path such as
   ``~/repos/my-docs/source/xlinks``.
3. Click **Save Folder** and then **Test Connection / Doctor**.
4. Confirm the header status badge displays **Connected**. If the folder lives
   inside a Git repository, the header also shows the active branch and changed
   file count.

Where Native Host Manifests Are Stored
--------------------------------------

**macOS**:

- Chromium browsers: ``~/Library/Application Support/<Browser>/NativeMessagingHosts/com.doxtr.xlink_host.json``
- Firefox: ``~/Library/Application Support/Mozilla/NativeMessagingHosts/com.doxtr.xlink_host.json``

**Linux**:

- Chromium browsers: ``~/.config/<browser>/NativeMessagingHosts/com.doxtr.xlink_host.json``
- Firefox: ``~/.mozilla/native-messaging-hosts/com.doxtr.xlink_host.json``

**Windows**:

- Manifest JSON files: ``%LOCALAPPDATA%\doxtr-xlink-host\manifests\``
- Chromium HKCU Registry: ``HKCU\Software\<Vendor>\<Browser>\NativeMessagingHosts\com.doxtr.xlink_host``
- Firefox HKCU Registry: ``HKCU\Software\Mozilla\NativeMessagingHosts\com.doxtr.xlink_host``
