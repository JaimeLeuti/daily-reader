"""Final check of a built issue. Usage: python3 tools/check.py YYYY-MM-DD   (run from the repo root)
Needs epubcheck: pip install --break-system-packages epubcheck"""
import json, sys
from datetime import date
from xml.dom import minidom
from epubcheck import EpubCheck
D = sys.argv[1]; f = f"issues/{date.fromisoformat(D):%d-%m-%y}.epub"
r = EpubCheck(f)
if not r.valid: sys.exit(f"{f} is not valid: {r.messages}")
if D not in json.load(open("log.json", encoding="utf-8")): sys.exit(f"{D} is missing from log.json")
minidom.parse("opds.xml")
if f not in open("opds.xml", encoding="utf-8").read(): sys.exit(f"{f} is missing from opds.xml")
print("OK:", f, "is valid, logged and in the catalog")
