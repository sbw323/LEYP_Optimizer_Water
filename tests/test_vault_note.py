"""The vault copy of the model assumptions is generated, never edited by hand."""

import importlib.util
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    "make_vault_note", os.path.join(ROOT, "tools", "make_vault_note.py"))
make_vault_note = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(make_vault_note)


def _generated():
    with open(make_vault_note.SOURCE, encoding="utf-8") as f:
        return make_vault_note.vault_note(f.read())


def test_vault_layout():
    note = _generated()
    assert not note.startswith("# ")
    assert note.rstrip().endswith("Cite as Join key: `Model_Assumptions_Water`")
    assert "This file is the source of truth" not in note
    assert "is the source of truth" in note


def test_committed_vault_note_matches_its_source():
    """Fails when the repo copy changed and the vault note was not regenerated."""
    with open(make_vault_note.DEFAULT_OUT, encoding="utf-8") as f:
        assert f.read() == _generated(), "run: python tools/make_vault_note.py"
