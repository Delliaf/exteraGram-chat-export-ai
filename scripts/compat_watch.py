"""Track upstream API sources and APK release signals. Never execute upstream code."""
import argparse
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "scripts" / "upstream-baseline.json"
SOURCES = {
    "exteraGram SDK source": "repos/exteraSquad/exteraGram/contents/plugins-pysdk/src",
    "exteraGram Android sources": "repos/exteraSquad/exteraGram/commits/HEAD",
    "exteraGram SDK builds": "repos/exteraSquad/plugins-pysdk-builds/commits/HEAD",
    "AyuGram public source": "repos/AyuGram/AyuGram4A/commits/HEAD",
}
AYU_FEED = "https://t.me/s/AyuGramReleases"
SHA = re.compile(r"[0-9a-f]{40}")


def fetch(url, github=False):
    headers = {"User-Agent": "chat-export-ai-upstream-watch"}
    if github:
        headers["Accept"] = "application/vnd.github+json"
        token = os.environ.get("GH_TOKEN")
        if token:
            headers["Authorization"] = "Bearer " + token
    with urlopen(Request(url, headers=headers), timeout=25) as response:
        data = response.read(4 * 1024 * 1024 + 1)
    if len(data) > 4 * 1024 * 1024:
        raise ValueError("Upstream response too large")
    return data.decode("utf-8")


def api(path):
    return json.loads(fetch("https://api.github.com/" + path, github=True))


def checked_sha(value):
    if not isinstance(value, str) or not SHA.fullmatch(value):
        raise ValueError("Unexpected upstream SHA")
    return value


def ayu_apk_post(page):
    # Telegram's public widget exposes message IDs and attachment filenames.
    # Limit detection to APK documents rather than unrelated channel announcements.
    parts = re.split(r'data-post="(?i:AyuGramReleases)/(\d+)"', page)
    ids = []
    for i in range(1, len(parts), 2):
        if re.search(r'[\w.-]+\.apk\b', parts[i+1], re.I):
            ids.append(int(parts[i]))
    if not ids:
        raise ValueError("No AyuGram APK posts detected; feed layout or access may have changed")
    return str(max(ids))


def snapshot():
    result = {}
    for key, path in SOURCES.items():
        data = api(path)
        if key == "exteraGram SDK source":
            # Track individual modules and package trees; unrelated root commits
            # do not change these fingerprints.
            result[key] = {entry["name"]: checked_sha(entry["sha"]) for entry in data}
        else:
            result[key] = checked_sha(data["sha"])
    result["AyuGram APK post"] = ayu_apk_post(fetch(AYU_FEED))
    return result


def changes(old, new):
    return sorted(key for key in old.keys() | new.keys() if old.get(key) != new.get(key))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record-baseline", action="store_true",
                        help="Maintainer only: record a reviewed upstream snapshot")
    args = parser.parse_args()
    current = snapshot()
    if args.record_baseline:
        BASELINE.write_text(json.dumps(current, indent=2, sort_keys=True) + "\n")
        print("Upstream snapshot recorded (not an Android compatibility certification).")
        return
    old = json.loads(BASELINE.read_text())
    changed = changes(old, current)
    report = {"changed": changed, "baseline": old, "current": current}
    Path("compat-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    lines = ["## Upstream change detected", "",
             "The following public sources differ from the recorded snapshot:",
             *["- " + key for key in changed], "",
             "Review the upstream API diff and run on-device smoke tests before changing compatibility metadata.",
             "Source changes alone do not prove an incompatibility.", "",
             "Details: compare the upstream sources against scripts/upstream-baseline.json in the repository."]
    Path("compat-issue.md").write_text("\n".join(lines) + "\n")
    print("Changed sources:", ", ".join(changed) or "none")
    # An upstream change is a review signal; network/parser errors fail the run.
    with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a") as out:
        print("changed=" + ("true" if changed else "false"), file=out)


if __name__ == "__main__":
    main()
