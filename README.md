# PDFMerger

Small weekend tool to merge multiple PDF files into one.

The idea is to have a tiny command line utility that can:

- take a list of PDF paths
- merge them in the given order
- optionally shuffle pages around in a simple way
- print a minimal summary of what happened

I am keeping this deliberately simple and dependency-light. The goal here is
to have something I can quickly throw at random PDF downloads when I just want
one combined file.

Nothing here assumes heavy workloads or production usage. This is just a
personal helper.

## Usage

Once installed in a virtualenv you can run:

```bash
pdfmerger input1.pdf input2.pdf -o merged.pdf
```

At the moment the tool only writes a small text placeholder that lists the
source files. That is enough for my personal use case where I mostly care
about the order and a single file to archive.
