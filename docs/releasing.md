# Maintainer checklist

1. Update the literal plugin version and CHANGELOG.md.
2. Run `python3 -m py_compile chat_export_ai.plugin` and `python3 test_chat_export_ai.py`.
3. Run `python3 scripts/build_index.py` and `python3 scripts/build_index.py --check`.
4. On Android, test installation, settings, direct chat, group, channel, forum topic, date/ID filters, attachments, cancellation/resume, failure during publication and legacy recovery. Record exact client builds and results; do not claim device verification if it was not performed.
5. Commit reviewed files, push main, and create a GitHub Release tagged `v<version>` from the exact commit. Include `chat_export_ai.plugin` and `SHA256SUMS.txt` as assets.
6. Verify that release asset bytes, main-branch plugin and catalog SHA-256 match. Never overwrite an existing version with different bytes.

Do not upload user exports, cache databases, tokens, logs containing private messages or credentials. Public releases must preserve the stable plugin ID.
