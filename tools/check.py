#!/usr/bin/env python3
"""Validate workbook containers without opening Excel or extracting files."""

import argparse
from pathlib import Path
from xml.etree import ElementTree
from zipfile import BadZipFile, ZipFile

EXCEL = Path(__file__).resolve().parents[1] / "excel"


def check(path, full):
    with ZipFile(path) as book:
        names = set(book.namelist())
        missing = {"[Content_Types].xml", "_rels/.rels", "xl/workbook.xml",
                   "xl/_rels/workbook.xml.rels"} - names
        if missing:
            raise ValueError(f"missing {sorted(missing)}")
        if not any(n.startswith("xl/worksheets/") and n.endswith(".xml") for n in names):
            raise ValueError("no worksheets")
        damaged = book.testzip()
        if damaged:
            raise ValueError(f"bad CRC: {damaged}")
        if full:
            for name in sorted(names):
                if name.endswith((".xml", ".rels")):
                    with book.open(name) as part:
                        ElementTree.parse(part)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["quick", "full"], nargs="?", default="full")
    args = parser.parse_args()
    files = sorted(p for p in EXCEL.rglob("*.xlsx") if not p.name.startswith("~$"))
    if not files:
        raise SystemExit("No .xlsx workbooks in excel/")
    for path in files:
        try:
            check(path, args.mode == "full")
        except (OSError, BadZipFile, ValueError, ElementTree.ParseError, RuntimeError) as error:
            raise SystemExit(f"{path}: {error}") from error
    print(f"Checked {len(files)} workbooks")
