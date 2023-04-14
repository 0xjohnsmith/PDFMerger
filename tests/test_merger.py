from pathlib import Path

import shutil

from pdfmerger.merger import PdfMergeError, merge_pdfs


def test_merge_pdfs_writes_index(tmp_path: Path) -> None:
    input_dir = tmp_path / "input"
    input_dir.mkdir()

    first = input_dir / "a.pdf"
    second = input_dir / "b.pdf"

    # create dummy files, the content does not matter for now
    first.write_bytes(b"%PDF-1.0\n")
    second.write_bytes(b"%PDF-1.0\n")

    output = tmp_path / "out.pdf"

    merge_pdfs([first, second], output)

    assert output.exists()
    content = output.read_text(encoding="utf-8").splitlines()
    assert content[0].startswith("# Merged PDF placeholder")
    assert "1." in content[1]
    assert "2." in content[2]


def test_merge_raises_for_missing_file(tmp_path: Path) -> None:
    missing = tmp_path / "missing.pdf"
    output = tmp_path / "out.pdf"

    try:
        merge_pdfs([missing], output)
    except PdfMergeError as exc:
        assert "does not exist" in str(exc)
    else:
        raise AssertionError("Expected PdfMergeError for missing input file")

