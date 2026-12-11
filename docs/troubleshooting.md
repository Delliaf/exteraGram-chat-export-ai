# Troubleshooting

| Symptom | Action |
| --- | --- |
| Plugin does not load | Verify client and SDK versions; inspect the plugin error log. |
| Export paused | Reopen the same chat and select a saved task; do not clear application data. |
| MediaStore ambiguous put | Update from v1; v2 explicitly selects a boxed Integer overload. |
| Old export stopped on publication | Use v1 recovery from the same chat and original account slot; retain the old cache. |
| Missing media | Inspect manifest status counts; select the required media types and a sufficient file limit and timeout. |
| FLOOD_WAIT | Allow Telegram's requested wait to expire; avoid repeated restarts. |
| Storage error | Free space on the device; ZIP generation needs temporary space plus the final Downloads copy. |
| Topic not detected | Select it manually from the topic list. |

Exported archives are ordinary local files, not encrypted. Clearing app data removes checkpoints. Deleting a checkpoint does not remove previously published files. If reporting a bug, provide client/build, SDK version, Android version, plugin version, format, media mode and sanitized error text only.
