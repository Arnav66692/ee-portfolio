"""Inline local images into docs/index.html and write build/index-single.html."""

import base64
import mimetypes
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "docs"
OUT = ROOT / "build" / "index-single.html"
LOCAL_SRC = re.compile(r'src="(img/[^"]+)"')


def to_data_uri(match: re.Match) -> str:
    path = SITE / match.group(1)
    if not path.is_file():
        sys.exit(f"missing image {path}")
    mime = mimetypes.guess_type(path.name)[0] or "image/webp"
    data = base64.b64encode(path.read_bytes()).decode()
    return f'src="data:{mime};base64,{data}"'


def main() -> None:
    html = (SITE / "index.html").read_text(encoding="utf-8")
    single, count = LOCAL_SRC.subn(to_data_uri, html)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(single, encoding="utf-8")
    print(f"inlined {count} image(s), wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
