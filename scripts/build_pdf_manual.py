"""Build FrameGap-manual.pdf from docs/ (pandoc + headless Chrome/Chromium).

    python scripts/build_pdf_manual.py [-o FrameGap-manual.pdf]

Pages follow the mkdocs.yml navigation; notebooks are converted with their stored outputs.
The ``::: module`` API directives are replaced by the module docstrings.
"""

from __future__ import annotations

import argparse
import importlib
import inspect
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PAGES = ["index.md", "installation.md", "quickstart.md", "laptop.md", "data.md", "pathways.md", "model.md",
         "ranking.md",
         "hse.md", "alignment.md", "tutorials/01_screen_and_rank.ipynb", "tutorials/02_hse_check.ipynb",
         "tutorials/03_band_edges.ipynb", "tutorials/04_conduction_pathway.ipynb", "worked_example.md",
         "validation.md", "cli.md", "api.md", "faq.md"]
CSS = """body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5pt;line-height:1.45;margin:0 1.5cm}
h1{border-bottom:2px solid #2f6db5;padding-bottom:4px;page-break-before:always}
header h1.title{page-break-before:avoid;font-size:30pt;border:none;margin-top:5cm}
header{page-break-after:always}nav#TOC{page-break-after:always}
pre,code{font-family:'DejaVu Sans Mono',monospace;font-size:8.5pt}pre{background:#f4f6f8;padding:6px;
white-space:pre-wrap}table{border-collapse:collapse;font-size:9pt}td,th{border:1px solid #ccc;padding:3px 6px}
img{max-width:100%}"""


def notebook_md(path: Path) -> str:
    nb = nbformat.read(path, 4)
    out = []
    for c in nb.cells:
        if c.cell_type == "markdown":
            out.append(c.source)
            continue
        out.append("```python\n" + c.source + "\n```")
        for o in c.get("outputs", []):
            txt = o.get("text") or o.get("data", {}).get("text/plain")
            img = o.get("data", {}).get("image/png")
            if img:
                out.append(f"![](data:image/png;base64,{img.strip()})")
            elif txt:
                out.append("```text\n" + str(txt).rstrip() + "\n```")
    return "\n\n".join(out)


def api_md(text: str) -> str:
    def repl(m):
        mod = importlib.import_module(m.group(1))
        return f"### `{m.group(1)}`\n\n```text\n{inspect.getdoc(mod) or ''}\n```"
    return re.sub(r"^::: ([\w.]+)\s*$", repl, text, flags=re.M)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("-o", "--output", default=str(ROOT / "FrameGap-manual.pdf"))
    a = p.parse_args()
    from framegap import __version__

    parts = []
    for page in PAGES:
        f = DOCS / page
        text = notebook_md(f) if f.suffix == ".ipynb" else f.read_text()
        text = re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]*\.(md|ipynb)(#[^)]*)?\)", r"\1", text)  # internal links
        parts.append(api_md(text) if page == "api.md" else text)
    chrome = next((c for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
    if not shutil.which("pandoc") or not chrome:
        raise SystemExit("needs pandoc and Chrome/Chromium on PATH")
    with tempfile.TemporaryDirectory() as tmp:
        md, html, css = Path(tmp, "m.md"), Path(tmp, "m.html"), Path(tmp, "m.css")
        md.write_text("\n\n".join(parts))
        css.write_text(CSS)
        subprocess.run(["pandoc", str(md), "-s", "--toc", "--toc-depth=2", "--metadata", "title=FrameGap manual",
                        "--metadata", f"subtitle=Version {__version__}", "--metadata", "author=Zakir Ullah",
                        "-c", str(css), "--embed-resources", "-o", str(html)], check=True)
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={Path(a.output).resolve()}", html.as_uri()], check=True,
                       capture_output=True)
    print("manual ->", a.output)


if __name__ == "__main__":
    main()
