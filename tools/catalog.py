"""Rebuild opds.xml from the newest 14 EPUBs in issues/. Run from the repo root."""
import glob, os
from datetime import datetime
BASE = "https://jaimeleuti.github.io/daily-reader/"
def day(f): return datetime.strptime(os.path.basename(f)[:11], "%d-%b-%Y")
def stamp(f): return f"{day(f):%Y-%m-%d}"
files = sorted(glob.glob("issues/*-daily-reader.epub"), key=day, reverse=True)[:14]
K = "application/atom+xml;profile=opds-catalog;kind=acquisition"
entries = "".join(f"""
  <entry>
    <title>{day(f):%d %b} Daily Reader</title>
    <id>urn:daily-reader:{stamp(f)}</id>
    <updated>{stamp(f)}T06:00:00Z</updated>
    <content type="text">Chinese, world news, finance and a wild card.</content>
    <link rel="http://opds-spec.org/acquisition/open-access" type="application/epub+zip" href="{BASE}{f}"/>
  </entry>""" for f in files)
open("opds.xml", "w", encoding="utf-8").write(f"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:opds="http://opds-spec.org/2010/catalog">
  <id>urn:daily-reader:catalog</id>
  <title>Daily Reader</title>
  <updated>{stamp(files[0])}T06:00:00Z</updated>
  <author><name>Daily Reader</name></author>
  <link rel="self" type="{K}" href="{BASE}opds.xml"/>
  <link rel="start" type="{K}" href="{BASE}opds.xml"/>{entries}
</feed>
""")
