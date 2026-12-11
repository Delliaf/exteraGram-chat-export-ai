# Export format reference

The JSON schema identifier is `chat_export_ai_v2`. The top-level object contains the dialog ID, name, UTC timezone, participant names, topic labels, selected filters, media status counts and messages. ZIP archives also contain a manifest with the same header information.

Messages have Telegram IDs, Unix timestamps (seconds), sender keys, direction and text. Optional fields include replies, forwards, edits, albums, service action names, entities, reaction counts and media metadata. Entity offsets use Telegram UTF-16 code units, not Python string indices. IDs are scoped to the exported chat.

AI Markdown uses compact participant aliases such as `@1`, reply references `>123`, topic markers `~42` and UTC day headings. It is not a lossless replacement for JSON.

## Attachment statuses

- `saved`: a local file was copied into the workspace and included in a successful ZIP.
- `metadata`, `filtered`, `too_large`, `unknown_size`, `unsupported`: omitted according to settings or media availability/type.
- `not_downloaded`, `timeout`, `download_error`, `copy_error`, `retry_error`: file was not obtained or copied successfully.
- `restricted`, `unavailable`, `media_changed`: no retry download is performed for that file.

Always inspect the manifest and media status counts before treating an archive as complete. Known-size attachments are checked against the expected size; size checks are not a cryptographic proof of original Telegram content.
