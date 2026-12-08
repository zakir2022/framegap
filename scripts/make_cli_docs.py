"""Regenerate docs/cli.md from the argparse help texts: python scripts/make_cli_docs.py"""

import contextlib
import io
from pathlib import Path

from framegap.cli import main

CMDS = ["check", "pathway", "featurize", "train", "finetune", "screen", "bundle", "parse",
        "collect", "compare", "rerank", "edges", "fetch"]


def helptext(args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.suppress(SystemExit):
        main(args)
    return buf.getvalue().rstrip()


def build() -> str:
    out = ["# Command line", "",
           "Generated from `framegap <command> --help` by `scripts/make_cli_docs.py`.", "",
           "```text", helptext(["--help"]), "```", ""]
    for c in CMDS:
        out += [f"## `framegap {c}`", "", "```text", helptext([c, "--help"]), "```", ""]
    return "\n".join(out)


if __name__ == "__main__":
    Path(__file__).resolve().parents[1].joinpath("docs", "cli.md").write_text(build())
