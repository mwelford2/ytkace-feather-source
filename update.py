import json
import re
import sys
from pathlib import Path

release = json.load(sys.stdin)
icon = Path("icon.txt").read_text().strip()

for asset in release["assets"]:
    match = re.fullmatch(
        r"YTKACE_(\d+\.\d+\.\d+)_YouTube_(\d+\.\d+\.\d+)\.ipa",
        asset["name"]
    )
    if match:
        break
else:
    raise SystemExit("No compatible IPA found")

version, youtube = match.groups()

entry = {
    "version": version,
    "date": release["published_at"],
    "size": asset["size"],
    "downloadURL": asset["browser_download_url"],
    "localizedDescription": release["body"] or ""
}

source = {
    "name": "YTKACE",
    "identifier": "com.itzzace.feather",
    "iconURL": icon,
    "website": "https://github.com/itzzace/ytkace",
    "apps": [{
        "name": "YTKACE",
        "bundleIdentifier": "com.google.ios.youtube",
        "developerName": "itzzace",
        "subtitle": f"YouTube {youtube} • iOS 17+",
        "iconURL": icon,
        "version": version,
        "versionDate": entry["date"],
        "size": entry["size"],
        "downloadURL": entry["downloadURL"],
        "localizedDescription": "Unofficial YouTube enhancement.",
        "versions": [entry]
    }],
    "news": []
}

Path("source.json").write_text(
    json.dumps(source, indent=2, ensure_ascii=False) + "\n"
)
