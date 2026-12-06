"""Generate the vault note Model_Assumptions_LEYP-Water from the repo copy.

docs/waterMODEL_ASSUMPTIONS.md is the source of truth. The vault note carries
the same content in the vault's layout: no H1 title (the note's file name is its
title), a provenance line in place of the repo's "source of truth" paragraph,
and the join key as the last line.

    python tools/make_vault_note.py            # writes docs/vault/Model_Assumptions_LEYP-Water.md
    python tools/make_vault_note.py OUT.md     # writes OUT.md
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "docs", "waterMODEL_ASSUMPTIONS.md")
DEFAULT_OUT = os.path.join(ROOT, "docs", "vault", "Model_Assumptions_LEYP-Water.md")
JOIN_KEY = "Model_Assumptions_Water"
PROVENANCE = (
    "Generated from `docs/waterMODEL_ASSUMPTIONS.md` in the LEYP_Optimizer_Water repository, "
    "which is the source of truth. If the two disagree, this copy is stale: regenerate it "
    "with `tools/make_vault_note.py`."
)


def vault_note(source_text):
    """The vault version of the assumptions document."""
    lines = source_text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
        while lines and not lines[0].strip():
            lines = lines[1:]
    text = "\n".join(lines)
    text, n = re.subn(r"\*\*This file is the source of truth\.\*\*.*?(?=\n\n)", PROVENANCE,
                      text, count=1, flags=re.S)
    if n != 1:
        raise ValueError("source-of-truth paragraph not found in the source document")
    return text.rstrip() + f"\n\nCite as Join key: `{JOIN_KEY}`\n"


def main(argv):
    out = argv[1] if len(argv) > 1 else DEFAULT_OUT
    with open(SOURCE, encoding="utf-8") as f:
        note = vault_note(f.read())
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(note)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main(sys.argv)
