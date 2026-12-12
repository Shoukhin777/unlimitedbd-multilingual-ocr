# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import csv,io,subprocess
def languages(d):
    ls=rows(d["languages"],8)
    if not ls or len(set(ls))!=len(ls) or any(not isinstance(x,str) or not re.fullmatch(r"[a-z]{3}(?:_[a-z]{3})?",x) for x in ls):raise ValueError("invalid languages")
    return ls
def parse(tsv):
    if not isinstance(tsv,str) or len(tsv)>1000000:raise ValueError("TSV limit")
    reader=csv.DictReader(io.StringIO(tsv),delimiter="\t")
    if not {"level","page_num","left","top","width","height","conf","text"}<=set(reader.fieldnames or []):raise ValueError("missing fields")
    out=[]
    for row in reader:
        if row["level"]!="5" or not (row["text"] or "").strip():continue
        cf=float(row["conf"])
        if not math.isfinite(cf) or not 0<=cf<=100:raise ValueError("confidence")
        box={k:num(int(row[k]),0,100000) for k in ("left","top","width","height")}
        out.append(dict(box,page=num(int(row["page_num"]),1,10000),text=text(row["text"],2000),confidence=cf))
        if len(out)>10000:raise ValueError("word limit")
    return {"words":out,"count":len(out)}
def run(d):return dict(parse(d["tsv"]),languages=languages(d))
def live(d,exe,image):
    ls=languages(d);p=Path(exe).resolve(strict=True);f=Path(image).resolve(strict=True)
    if p.name.lower() not in ("tesseract","tesseract.exe") or not p.is_file() or not f.is_file() or f.suffix.lower() not in (".png",".jpg",".jpeg",".tif",".tiff") or f.stat().st_size>32*1024**2:raise ValueError("invalid local source")
    r=subprocess.run([str(p),str(f),"stdout","-l","+".join(ls),"tsv"],capture_output=True,check=True,timeout=90)
    return dict(parse(r.stdout.decode("utf-8")),languages=ls)
