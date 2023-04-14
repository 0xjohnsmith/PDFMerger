from pathlib import Path
from typing import Iterable, List


class PdfMergeError(Exception):
    pass


def _ensure_files_exist(files: Iterable[Path]) -> List[Path]:
    resolved = []
    for path in files:
        if not path.exists():
            raise PdfMergeError(f"Input file does not exist: {path}")
        if not path.is_file():
            raise PdfMergeError(f"Input path is not a file: {path}")
        resolved.append(path)
    return resolved


def merge_pdfs(inputs: Iterable[Path], output: Path) -> None:
    """
    Merge multiple PDF files into a single output file.

    This implementation deliberately avoids pulling in a heavy dependency just
    to satisfy quick local usage. For now this writes a tiny placeholder with
    the list of source files so that the CLI behaviour can be exercised without
    needing an actual PDF engine.
    """
    files = _ensure_files_exist(inputs)

    output.parent.mkdir(parents=True, exist_ok=True)

    # For now we only store an index of the input files. This keeps the
    # implementation dependency free while still being easy to inspect in tests.
    with output.open("w", encoding="utf-8") as fh:
        fh.write("# Merged PDF placeholder\n")
        for index, path in enumerate(files, start=1):
            fh.write(f"{index}. {path}\n")
