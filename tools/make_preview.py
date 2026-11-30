"""Builds preview.html: a copy of index.html with every image from images/ embedded,
so it displays correctly even when opened on its own (e.g. in an app preview)."""
import base64, mimetypes, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text(encoding="utf-8")

def inline(match):
    path = root / match.group(2)
    if not path.is_file():
        return match.group(0)
    mime = mimetypes.guess_type(path.name)[0] or "image/jpeg"
    data = base64.b64encode(path.read_bytes()).decode()
    return f'{match.group(1)}data:{mime};base64,{data}{match.group(1)}'

html = re.sub(r'(["\'])(images/[^"\']+)\1', inline, html)
(root / "preview.html").write_text(html, encoding="utf-8")
print("wrote", root / "preview.html")
