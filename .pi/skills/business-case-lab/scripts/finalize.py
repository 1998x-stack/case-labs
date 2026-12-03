#!/usr/bin/env python3
"""Structural gate for paired case artifacts; standard library only."""
import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from html.parser import HTMLParser

SLIDES = re.compile(r"ppt/slides/slide[0-9]+\.xml")
NOTES = re.compile(r"ppt/notesSlides/notesSlide[0-9]+\.xml")
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = set()
    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inspect(folder):
    html = folder / "index.html"
    ppt = folder / "slides.pptx"
    for path in (html, ppt):
        require(path.is_file() and not path.is_symlink(), f"Missing/nonregular artifact: {path.name}")
    page = Page()
    page.feed(html.read_text(encoding="utf-8"))
    require({"html", "head", "title", "body", "script"} <= page.tags, "HTML lacks document structure or script")
    with zipfile.ZipFile(ppt) as z:
        require(z.testzip() is None, "Corrupt PPTX ZIP")
        names = set(z.namelist())
        require({"[Content_Types].xml", "_rels/.rels", "ppt/presentation.xml"} <= names, "Missing OOXML parts")
        presentation = ET.fromstring(z.read("ppt/presentation.xml"))
        size = presentation.find(P+"sldSz")
        require(size is not None and int(size.get("cy", "0")) > 0 and abs(int(size.get("cx", "0"))/int(size.get("cy"))-16/9)<0.02, "PPTX must be 16:9")
        slides = sorted(n for n in names if SLIDES.fullmatch(n))
        notes = sorted(n for n in names if NOTES.fullmatch(n))
        declared = presentation.findall(P+"sldIdLst/"+P+"sldId")
        require(bool(slides) and len(declared)==len(slides), "Slide count inconsistent")
        require(len(notes)==len(slides), "Require one notes part per slide")
        editable = False
        used_notes = set()
        for n in slides:
            root = ET.fromstring(z.read(n))
            editable |= any((t.text or "").strip() for t in root.iter(A+"t"))
            rel = "ppt/slides/_rels/"+n.rsplit("/",1)[-1]+".rels"
            require(rel in names, f"Missing slide relationships: {n}")
            targets = [x.get("Target", "") for x in ET.fromstring(z.read(rel)) if x.get("Type","").endswith("/notesSlide")]
            require(len(targets)==1, f"Missing/ambiguous notes relationship: {n}")
            import posixpath
            target = posixpath.normpath(posixpath.join("ppt/slides", targets[0]))
            if targets[0].startswith("/"):
                target = targets[0].lstrip("/")
            require(target in notes and target not in used_notes, f"Invalid or shared notes part: {n}")
            used_notes.add(target)
            nr = ET.fromstring(z.read(target))
            # Exclude slide-number and other inherited placeholders.
            bodies = [sp for sp in nr.iter(P+"sp") if any(ph.get("type")=="body" for ph in sp.iter(P+"ph"))]
            require(any((t.text or "").strip() for sp in bodies for t in sp.iter(A+"t")), f"Empty speaker notes: {n}")
        require(editable, "No native editable slide text found")
    return {"entry":"index.html", "slides":"slides.pptx", "html_sha256":digest(html), "slides_sha256":digest(ppt), "slide_count":len(slides)}

def finalize(folder, check=False):
    folder = Path(folder)
    path = folder / "case.json"
    require(path.is_file() and not path.is_symlink(), "Existing case.json required")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(manifest, dict) and manifest.get("schema_version")==1, "Unsupported manifest")
    actual = inspect(folder)
    if check:
        require(all(manifest.get(k)==v for k,v in actual.items()), "Manifest artifact metadata differs")
    else:
        manifest.update(actual)
        temp = path.with_suffix(".json.tmp")
        require(not temp.exists() and not temp.is_symlink(), "Temporary path already exists")
        try:
            with temp.open("x",encoding="utf-8") as f:
                f.write(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n")
            temp.replace(path)
        finally:
            if temp.exists():
                temp.unlink()
    return actual

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(finalize(args.folder,args.check),ensure_ascii=False,indent=2))
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f"FAIL: {exc}",file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
