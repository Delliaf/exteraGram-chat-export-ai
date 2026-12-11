# Maintenance

The weekly upstream check compares public exteraGram SDK module fingerprints,
client source commits, SDK build commits, and the latest APK document post in
AyuGram's official release channel against a recorded snapshot.
The public AyuGram Android source may lag released APKs.

A detected change opens a maintenance issue (one open issue at a time).
The maintainer-side scheduled check runs its installed regression suite and validates the catalog index. GitHub CI checks the current plugin on pushes and pull requests.
Network or parser failures fail the check rather than silently reporting success.
The latest JSON report is retained by the scheduled checker.

After reviewing changes and testing on-device, a maintainer may update the
snapshot with `python3 scripts/compat_watch.py --record-baseline`.
Dependabot proposes GitHub Actions updates for review.
No upstream code is executed by the watcher. No automatic code rewrites or
untested plugin releases are performed.

## Artwork

`assets/icon.png` is the project artwork; `assets/icon-256.png` is the README
preview and `assets/icon-512.webp` is a static sticker candidate.
The client metadata expects a Telegram sticker-pack reference, not a local
image path. Until a public sticker pack exists, the plugin retains its
existing supported icon reference.
