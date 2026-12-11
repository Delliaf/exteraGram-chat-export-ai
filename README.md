<div align="center">

<img src="assets/icon-256.png" width="144" alt="Chat Export + AI icon">

# Chat Export + AI

**Local Telegram history export for exteraGram and compatible Android clients**

[![Release](https://img.shields.io/github/v/release/Delliaf/exteraGram-chat-export-ai?label=release)](https://github.com/Delliaf/exteraGram-chat-export-ai/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Delliaf/exteraGram-chat-export-ai/total)](https://github.com/Delliaf/exteraGram-chat-export-ai/releases)
![Python](https://img.shields.io/badge/Python-3.11-3776AB)
![SDK](https://img.shields.io/badge/exteraGram_SDK-1.4.4.3-258bd2)

[**Download plugin**](https://github.com/Delliaf/exteraGram-chat-export-ai/releases/latest) ·
[**Add to exteraGram catalog**](https://t.me/exteraPluginRepo?git=https%3A%2F%2Fgithub.com%2FDelliaf%2FexteraGram-chat-export-ai) ·
[Русский](docs/README.ru.md)

</div>

Export the accessible history of a selected conversation, group, channel or forum topic directly on Android. Keep a readable archive or generate compact Markdown for analysis in an AI tool of your choice. The plugin does not send exports to AI providers or other third-party services.

> **Compatibility status:** Python logic has been tested with simulated Telegram responses. The current release still needs verification on real Android builds. The interface is currently in Russian. AyuGram compatibility is intended, not certified.

## Features

| Feature | Details |
| --- | --- |
| Selective exports | Message count, inclusive UTC dates, inclusive message IDs, text or filename search, sender, direction, message type |
| Forum topics | Entire history, active topic or manually selected topics |
| Output | Markdown, JSON, TXT, HTML, or ZIP bundles |
| Attachments | Metadata only, copy downloaded files, or request available files; type and size filters |
| Resume | SQLite checkpoints, pause/resume, retry missing attachments, recover v1 checkpoints |
| Offline reading | Local HTML with supported media playback and reply links |
| Privacy | User-initiated exports, local storage, no third-party endpoints or extra Python packages |

## Installation

**Option A — GitHub Releases**

1. Download `chat_export_ai.plugin` from the [latest release](https://github.com/Delliaf/exteraGram-chat-export-ai/releases/latest).
2. Open it in exteraGram and review the installation/security prompt. Plugins from external sources may require enabling Unknown sources.
3. Enable **Chat Export + AI** in the plugin manager.

**Option B — in-app repository**

Open the [catalog link](https://t.me/exteraPluginRepo?git=https%3A%2F%2Fgithub.com%2FDelliaf%2FexteraGram-chat-export-ai), or add this Git repository URL in the plugin catalog:

```text
https://github.com/Delliaf/exteraGram-chat-export-ai
```

The catalog index records the plugin version, byte size and SHA-256. Updates can be offered through compatible versions of the exteraGram catalog.

## Usage

1. Open a conversation, group or channel and choose **Экспорт чата / AI** in its action menu.
2. Select a new export (or a saved task). For forums, choose the topic scope.
3. Choose an output format and enter any filters. Zero means unlimited for the message count and attachment size.
4. For ZIP exports, select an attachment mode. Additional settings are available in the plugin manager.
5. Find the result in `Download/ChatExports/`. Open the menu again to pause a running task or resume a saved task.

Dates are UTC, and the message limit is applied after filtering (per selected topic when exporting individual topics). Attachments are copied only for ZIP exports.

## Export formats

| Format | Contents |
| --- | --- |
| AI Markdown | Compact participant aliases, Telegram message IDs, reply references, timestamps and text |
| HTML + JSON ZIP | Offline HTML, structured JSON, manifest and optional attachments |
| Full ZIP | HTML, JSON, Markdown, TXT, manifest and optional attachments |
| JSON | Machine-readable messages, participants and metadata |
| TXT | Readable plain-text history |
| HTML | Standalone text archive without copied attachments |

See [format and status reference](docs/formats.md) and [troubleshooting](docs/troubleshooting.md).

## Compatibility

- exteraGram 12.5.1+ and plugin SDK 1.4.4.3+ are the declared baseline; Python 3.11 / Chaquopy 16.
- Android 10+ uses MediaStore; older Android versions use the public Downloads directory and may need storage permissions.
- Other Telegram forks, including AyuGram, may expose different Java APIs. Report build-specific issues with sanitized logs.
- Secret chats, protected content and self-destructing messages are intentionally excluded. Telegram access restrictions, deleted messages and unavailable media can make exports incomplete.

## Maintenance

[Automated upstream checks](docs/maintenance.md) track SDK and client changes and run regression tests.

## Development

```sh
python3 -m py_compile chat_export_ai.plugin
python3 test_chat_export_ai.py
python3 scripts/build_index.py --check
```

The tests use Python stubs; they do not require a Telegram account. For releases, see [maintainer checklist](docs/releasing.md), [changelog](CHANGELOG.md) and [security policy](SECURITY.md).

Unofficial community project; not affiliated with Telegram, exteraGram or AyuGram. The public source is provided for inspection; no explicit open-source license has been selected yet.
