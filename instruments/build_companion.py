"""Render paper/companion.md to paper/companion.pdf with Python-Markdown and headless Chrome.

Run from any directory with an environment that provides `markdown`. Set CHROME to
override browser discovery.
"""
import os
from pathlib import Path
import shutil
import subprocess

import markdown

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "paper" / "companion.md"
PREREG = ROOT / "register" / "prereg-log.md"
HTML = ROOT / "paper" / ".companion-render.html"
PDF = ROOT / "paper" / "companion.pdf"


def browser():
    candidates = [
        os.environ.get("CHROME"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chrome"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for candidate in candidates:
        if candidate and (shutil.which(candidate) or Path(candidate).is_file()):
            return candidate
    raise RuntimeError("Chrome was not found; set CHROME to the browser executable")


def main():
    document = SOURCE.read_text(encoding="utf-8")
    prereg_start = document.index("# Appendix: archive section-date index")
    prereg_end = document.index("# Appendix C.", prereg_start)
    document = document[:prereg_start] + PREREG.read_text(encoding="utf-8") + "\n\n" + document[prereg_end:]
    rendered = markdown.markdown(document, extensions=["tables", "fenced_code", "toc"])
    css = """body{font-family:-apple-system,Helvetica,Arial,sans-serif;font-size:10.5pt;line-height:1.35;max-width:7.2in;margin:0.6in auto;color:#111}
h1{font-size:18pt;margin-top:1.4em;page-break-before:always}h1:first-of-type{page-break-before:auto}h2{font-size:13.5pt;margin-top:1.2em}h3{font-size:11.5pt}
table{border-collapse:collapse;font-size:7.6pt;width:100%;margin:0.6em 0}th,td{border:1px solid #bbb;padding:2px 4px;vertical-align:top;word-break:break-word}
img{max-width:100%;height:auto;margin:0.4em 0}code{font-size:9pt}p{margin:0.45em 0}li{margin:0.15em 0}"""
    HTML.write_text(
        f"<!doctype html><html><head><meta charset='utf-8'><title>Companion</title><style>{css}</style></head><body>{rendered}</body></html>",
        encoding="utf-8",
    )
    try:
        result = subprocess.run(
            [browser(), "--headless=new", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
            capture_output=True,
            text=True,
            timeout=300,
        )
        if result.returncode:
            raise RuntimeError(result.stderr or result.stdout)
    finally:
        HTML.unlink(missing_ok=True)
    print(f"written {PDF} ({PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
