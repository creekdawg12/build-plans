#!/usr/bin/env python3
"""Copy a plan PDF into pdf/ with a lossless shrink, then prove nothing changed.

    python3 tools/add_pdf.py "The Plan - Rev B.pdf" the-plan-rev-b

Writes pdf/the-plan-rev-b.pdf and prints the page count and size for plans.json.
It also prints the PDF's metadata and its embedded files, because those go public
with it: read them before pushing (README, "Before a PDF goes up").

The shrink only repacks the file. Pages, images and embedded files are untouched,
and the script checks that: same page count, same embedded files, and the first,
middle and last pages must render the same before and after.

Needs: pip install pikepdf, and pdftoppm (poppler-utils) for the render check.
Pass --as-is to copy the file byte for byte (use it for a signed PDF, or one that
carries Content Credentials, since repacking breaks those).
"""
import hashlib
import os
import shutil
import subprocess
import sys

import pikepdf


def render(path, page):
    done = subprocess.run(
        ["pdftoppm", "-f", str(page), "-l", str(page), "-r", "50", "-png", path],
        capture_output=True, check=True,
    )
    return hashlib.md5(done.stdout).hexdigest()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_is = "--as-is" in sys.argv
    if len(args) != 2:
        sys.exit(__doc__)
    src, slug = args
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dst = os.path.join(root, "pdf", slug + ".pdf")

    with pikepdf.open(src) as pdf:
        pages = len(pdf.pages)
        attached = sorted(pdf.attachments.keys())
        info = {str(k): str(v) for k, v in (pdf.docinfo or {}).items()}
        if not as_is:
            pdf.save(dst, object_stream_mode=pikepdf.ObjectStreamMode.generate,
                     recompress_flate=True, compress_streams=True)
    if as_is or os.path.getsize(dst) >= os.path.getsize(src):
        shutil.copyfile(src, dst)          # no gain, or asked to leave it alone

    with pikepdf.open(dst) as out:
        if len(out.pages) != pages or sorted(out.attachments.keys()) != attached:
            os.remove(dst)
            sys.exit("Stopped: the copy lost pages or embedded files. Nothing was written.")
    for page in sorted({1, max(1, pages // 2), pages}):
        if render(src, page) != render(dst, page):
            os.remove(dst)
            sys.exit(f"Stopped: page {page} renders differently in the copy. Nothing was written.")

    before, after = os.path.getsize(src) / 1e6, os.path.getsize(dst) / 1e6
    print(f"Wrote pdf/{slug}.pdf  ({before:.1f} MB to {after:.1f} MB)")
    print(f'For plans.json:  "href": "pdf/{slug}.pdf", "pages": {pages}, "mb": {after:.1f}')
    print("\nGoes public with the file. Read before pushing:")
    for key in ("/Title", "/Author", "/Creator", "/Subject", "/Keywords"):
        if info.get(key):
            print(f"  {key[1:]:9s} {info[key]}")
    print(f"  Embedded  {', '.join(attached) if attached else 'none'}")


if __name__ == "__main__":
    main()
