# PDFMerger

Small weekend tool to merge multiple PDF files into one.

The idea is to have a tiny command line utility that can:

- take a list of PDF paths
- merge them in the given order
- optionally shuffle pages around in a simple way
- print a minimal summary of what happened

I am keeping this deliberately simple and dependency‑light. The goal here is
to have something I can quickly throw at random PDF downloads when I just want
one combined file.

Nothing here assumes heavy workloads or production usage. This is just a
personal helper.

