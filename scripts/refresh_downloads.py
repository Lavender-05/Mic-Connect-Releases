"""Refresh the two public README download links from the latest published release."""
import json
from pathlib import Path
import re
import sys

REPO = "Lavender-05/SwiftConnect-Releases"
START = "<!-- swiftconnect-downloads:start -->"
END = "<!-- swiftconnect-downloads:end -->"


def update(readme, release):
    tag = release.get("tag_name")
    if not isinstance(tag, str) or not re.fullmatch(r"v(0|[1-9][0-9]{0,3})\.(0|[1-9][0-9]{0,3})\.(0|[1-9][0-9]{0,3})", tag):
        raise ValueError("Invalid release tag")
    if release.get("draft") is not False or release.get("prerelease") is not False:
        raise ValueError("Only published stable releases are eligible")
    version=tuple(map(int,tag[1:].split(".")))
    suffix=f"-{tag}" if version >= (2,4,3) else ""
    exe, apk = f"SwiftConnect{suffix}.exe", f"SwiftConnect{suffix}.apk"
    assets = {a["name"] for a in release["assets"]}
    if not {exe, apk}.issubset(assets):
        raise ValueError("Missing expected release assets")
    base=f"https://github.com/{REPO}/releases/latest/download"
    table = [
        START,
        "| **Windows** | **Android** |",
        "| :---: | :---: |",
        "| Windows 10 or 11 · x64 | Android 10 or newer |",
        f"| **[Download {exe}]({base}/{exe})** | **[Download {apk}]({base}/{apk})** |",
        END,
    ]
    if readme.count(START)!=1 or readme.count(END)!=1 or readme.index(START)>=readme.index(END):
        raise ValueError("Download markers are missing or ambiguous")
    return readme[:readme.index(START)]+"\n".join(table)+readme[readme.index(END)+len(END):]


if __name__=="__main__":
    readme=Path(sys.argv[1]);release=json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    old=readme.read_text(encoding="utf-8");new=update(old,release)
    if new!=old:readme.write_text(new,encoding="utf-8")
