# Changelog

## 2.0.1

- Record successful MediaStore publication and clear pending state in one checkpoint commit.
- Explicitly type the Java String array used in MediaStore recovery queries.
- Preserve message history when attachment loader APIs are unavailable; report a media error.
- Detect invalid forum topic response shapes and changed attachment sizes during ZIP creation.
- Add regression tests for boxed Integer fallback, missing loader, archive path containment and attachment size integrity.
- Add a verified exteraGram catalog index, bilingual documentation and release assets.

## 2.0.0

- Rework history pagination, filtering, media selection and output formats.
- Introduce resumable SQLite jobs and legacy v1 recovery.
- Fix ambiguous ContentValues overload and premature completion state in v1.
- Add offline HTML, JSON metadata, compact Markdown and plain-text output.
