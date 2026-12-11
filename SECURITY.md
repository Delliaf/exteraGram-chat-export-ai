# Security and privacy

Chat Export + AI is intended only for user-initiated exports of the selected accessible Telegram chat. It does not use external AI APIs, upload archive content, read secret chats or intentionally bypass content protection.

The plugin uses the host client's authenticated Telegram APIs and local storage. Temporary checkpoints may contain message text and media. Published files in Downloads are not encrypted; protect them and share only with intended recipients. Legacy recovery requires the original account slot because v1 did not store the account user ID in its checkpoint name.

Please do not report private chat content, credentials, device IDs or real exports in public issues. For a security-sensitive report, use GitHub's private vulnerability reporting if available, or contact the maintainer privately before publishing details. Include a minimal sanitized reproduction and client/plugin versions.

The tests cover selected logic; no independent security audit or Android device verification is claimed.
