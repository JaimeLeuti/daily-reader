"""Build one issue. Usage: python3 tools/build.py content.json   (run from the repo root)
content.json: {"date": "YYYY-MM-DD", "sections": [{"title": "...", "html": "<p>...</p>"}]}
Each section starts on a new page. html must be valid XHTML (close every tag, escape & as &amp;)."""
import json, sys, zipfile
from datetime import date
import xml.dom.minidom as minidom
data = json.load(open(sys.argv[1], encoding="utf-8"))
D = data["date"]; S = date.fromisoformat(D)
# Day and month first, no author: the e-reader only shows the start of a name.
T = f"{S:%d %b} Daily Reader"; OUT = f"issues/{S:%d-%b-%Y}-daily-reader.epub"
C = [(s["title"].replace("&amp;", "&").replace("&", "&amp;"), s["html"]) for s in data["sections"]]
CSS = """body{margin:0 .3em;line-height:1.45}h1{font-size:1.3em;margin:.2em 0 .6em}h2{font-size:1.05em;margin:1em 0 .2em}p{margin:0 0 .7em}.zh{font-size:1.15em;line-height:1.7}.s{font-size:.85em}"""
def X(t,b): return f'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><title>{t}</title><link rel="stylesheet" type="text/css" href="s.css"/></head><body>{b}</body></html>'
n=range(1,len(C)+1); uid=f"daily-reader-{D}"
opf=f'''<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">{uid}</dc:identifier><dc:title>{T}</dc:title><dc:language>en</dc:language><dc:language>zh-CN</dc:language><dc:date>{D}</dc:date><meta property="dcterms:modified">{D}T12:00:00Z</meta></metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="css" href="s.css" media-type="text/css"/>{"".join(f'<item id="c{i}" href="c{i}.xhtml" media-type="application/xhtml+xml"/>' for i in n)}</manifest><spine toc="ncx">{"".join(f'<itemref idref="c{i}"/>' for i in n)}</spine></package>'''
nav=X("Contents",'<nav epub:type="toc"><h1>Contents</h1><ol>'+"".join(f'<li><a href="c{i}.xhtml">{C[i-1][0]}</a></li>' for i in n)+'</ol></nav>')
ncx=f'<?xml version="1.0" encoding="UTF-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/></head><docTitle><text>{T}</text></docTitle><navMap>'+"".join(f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{C[i-1][0]}</text></navLabel><content src="c{i}.xhtml"/></navPoint>' for i in n)+'</navMap></ncx>'
for i in n: minidom.parseString(X(C[i-1][0], C[i-1][1]).encode("utf-8"))
text = json.dumps(data, ensure_ascii=False)
assert "\u2014" not in text, "Remove em dashes"
with zipfile.ZipFile(OUT,"w",zipfile.ZIP_DEFLATED) as z:
  z.writestr("mimetype","application/epub+zip",zipfile.ZIP_STORED)
  z.writestr("META-INF/container.xml",'<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
  for f,s in [("content.opf",opf),("nav.xhtml",nav),("toc.ncx",ncx),("s.css",CSS)]: z.writestr("OEBPS/"+f,s)
  for i in n: z.writestr(f"OEBPS/c{i}.xhtml",X(C[i-1][0],f"<h1>{C[i-1][0]}</h1>"+C[i-1][1]))
print("built", OUT)
