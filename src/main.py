import argparse
from pathlib import Path

from pdfmerger.merger import PdfMergeError, merge_pdfs


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Merge multiple PDF files into a single output file."
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="Input PDF files to merge (in order).",
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Output PDF file path.",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    input_paths = [Path(p) for p in args.inputs]
    output_path = Path(args.output)

    try:
        merge_pdfs(input_paths, output_path)
    except PdfMergeError as exc:
        raise SystemExit(str(exc))


if __name__ == "__main__":
    main()
