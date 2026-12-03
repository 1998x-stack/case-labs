#!/usr/bin/env python3
"""Validate case manifests and build a deterministic, static Pages site."""
import argparse
import hashlib
import html
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
SLUG = re.compile(r"^\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*$")
SHA = re.compile(r"^[0-9a-f]{64}$")
def require(ok, msg):
    if not ok:
        raise ValueError(msg)
def checksum(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def load_cases():
    rows, ids = [], set()
    for folder in sorted((ROOT / "cases").iterdir()):
        if not folder.is_dir():
            continue
        require(SLUG.fullmatch(folder.name), f"Invalid case directory: {folder.name}")
        m = json.loads((folder / "case.json").read_text(encoding="utf-8"))
        required = ["id","slug","title","subtitle","summary","category","tags","duration_minutes","acts","slide_count","language","version","status","published_date","entry","slides","slides_sha256","html_sha256","sources","disclaimer"]
        require(all(k in m for k in required) and m.get("schema_version") == 1, f"Incomplete manifest: {folder.name}")
        require(m["slug"] == folder.name and m["id"] == folder.name[:3] and m["id"] not in ids, f"Duplicate/mismatched ID: {folder.name}")
        ids.add(m["id"])
        require(m["status"] in {"preview","published"}, f"Invalid status: {folder.name}")
        require(all(isinstance(m[k], str) and m[k].strip() for k in ["title","subtitle","summary","category","language","version","disclaimer"]), f"Empty text: {folder.name}")
        require(all(isinstance(m[k], int) and not isinstance(m[k], bool) and m[k]>0 for k in ["duration_minutes","acts","slide_count"]), f"Invalid counts: {folder.name}")
        require(isinstance(m["tags"],list) and all(isinstance(t,str) and t for t in m["tags"]), "Invalid tags")
        require(isinstance(m["sources"],list) and m["sources"] and all(isinstance(s,str) and s.startswith("https://") for s in m["sources"]), "HTTPS sources required")
        require(m["entry"] == "index.html" and m["slides"] == "slides.pptx", "Artifact paths must be canonical")
        require(all(isinstance(m[k],str) and SHA.fullmatch(m[k]) for k in ["html_sha256","slides_sha256"]), "Invalid SHA-256")
        page, ppt = folder / m["entry"], folder / m["slides"]
        require(page.is_file() and not page.is_symlink() and checksum(page) == m["html_sha256"], f"HTML checksum mismatch: {folder.name}")
        available = ppt.is_file()
        if available:
            require(not ppt.is_symlink() and checksum(ppt) == m["slides_sha256"], f"PPTX checksum mismatch: {folder.name}")
            with zipfile.ZipFile(ppt) as z:
                require(z.testzip() is None and "ppt/presentation.xml" in z.namelist(), f"Invalid PPTX: {folder.name}")
                count = sum(bool(re.fullmatch(r"ppt/slides/slide\d+\.xml", n)) for n in z.namelist())
                require(count == m["slide_count"], f"PPTX slide count mismatch: {folder.name}")
        require(m["status"] != "published" or available, f"Published case missing PPTX: {folder.name}")
        m["slides_available"] = available
        rows.append(m)
    require(rows, "No cases")
    return rows

def build(rows):
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    esc = html.escape
    cards = []
    for m in rows:
        base = "cases/" + m["slug"] + "/"
        dest = OUT / base
        dest.mkdir(parents=True)
        source = ROOT / base
        for name in ("index.html","case.json","slides.pptx"):
            if (source / name).is_file():
                shutil.copy2(source / name, dest / name)
        assets = source / "assets"
        if assets.is_dir():
            require(not assets.is_symlink() and not any(p.is_symlink() for p in assets.rglob("*")), "Symlinks in assets")
            shutil.copytree(assets, dest / "assets")
        tags = "".join(f"<span>{esc(t)}</span>" for t in m["tags"])
        download = f'<a class="secondary" href="{base}slides.pptx" download>下载 PPTX · {m["slide_count"]} 页</a>' if m["slides_available"] else '<span class="pending">PPTX 待归档</span>'
        cards.append(f'<article class="case" data-category="{esc(m["category"],quote=True)}"><div class="id">CASE LAB {esc(m["id"])} · {esc(m["category"])}</div><h2>{esc(m["title"])}</h2><div class="meta">{esc(m["subtitle"])} · {m["duration_minutes"]}分钟 · {m["acts"]}幕</div><p>{esc(m["summary"])}</p><div class="tags">{tags}</div><div class="actions"><a class="primary" href="{base}">进入案例</a>{download}</div></article>')
    options = "".join(f'<option value="{esc(t,quote=True)}">{esc(t)}</option>' for t in sorted({m["category"] for m in rows}))
    template = (ROOT / "site/index.html").read_text(encoding="utf-8")
    for token, value in {"__COUNT__":str(len(rows)),"__MINUTES__":str(sum(m["duration_minutes"] for m in rows)),"__PPTS__":str(sum(m["slides_available"] for m in rows)),"__OPTIONS__":options,"__CARDS__":"\n".join(cards)}.items():
        require(token in template, f"Missing template token {token}")
        template = template.replace(token,value)
    (OUT / "index.html").write_text(template,encoding="utf-8")
    (OUT / "catalog.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (OUT / ".nojekyll").touch()

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true",help="Validate without writing dist")
    args=p.parse_args()
    rows=load_cases()
    if not args.check:
        build(rows)
    print(f"Validated {len(rows)} cases; {sum(m['slides_available'] for m in rows)} PPTX available")
