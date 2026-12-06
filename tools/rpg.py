#!/usr/bin/env python3
"""Local, provenance-first toolkit for preparing tabletop RPG adventures."""
from __future__ import annotations
import argparse, hashlib, json, os, re, shutil, subprocess, sys, unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MAX_READ = 6000
def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1048576),b""): h.update(b)
    return h.hexdigest()
def write(p,d):
    p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
def read(p,default=None): return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default
def slug(s):
    s="".join(c for c in unicodedata.normalize("NFKD",s.casefold()) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+","-",s).strip("-") or "registro"
def config():
    d=read(ROOT/".local/config.json",{})
    if not isinstance(d,dict): raise ValueError(".local/config.json debe ser un objeto JSON")
    return d

class RulesBridge:
    """Allowlisted, read-only wrapper around the real gameboard CLI."""
    def __init__(self):
        c=config()
        self.root=Path(os.environ.get("AVENTURAS_ENGINE_ROOT") or c.get("engine_root","")).expanduser().resolve()
        self.python=str(os.environ.get("AVENTURAS_ENGINE_PYTHON") or c.get("python",sys.executable))
        if not (self.root/"pyproject.toml").is_file() or not (self.root/"src/gameboard_rules").is_dir():
            raise RuntimeError("Configura engine_root o AVENTURAS_ENGINE_ROOT con gameboard-rules-engine")
        if not Path(self.python).is_file() and shutil.which(self.python) is None:
            raise RuntimeError("No se encuentra el intérprete: "+self.python)
    def run(self,args):
        if len(args)>24 or any(len(a)>2000 for a in args): raise ValueError("Argumentos fuera de límite")
        env=os.environ.copy(); env["PYTHONPATH"]=str(self.root/"src")+(os.pathsep+env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
        env["PYTHONIOENCODING"]="utf-8"; env["PYTHONUTF8"]="1"
        try: p=subprocess.run([self.python,"-B","-m","gameboard_rules","--root",str(self.root),*args],cwd=ROOT,env=env,stdin=subprocess.DEVNULL,capture_output=True,timeout=45,shell=False)
        except subprocess.TimeoutExpired as e: raise RuntimeError("CLI agotó 45 segundos; fallo operativo, sin evidencia") from e
        out=p.stdout.decode("utf-8",errors="replace"); err=p.stderr.decode("utf-8",errors="replace")
        try: d=json.loads(out)
        except json.JSONDecodeError as e: raise RuntimeError("CLI no devolvió JSON: "+(err or out)[:1000]) from e
        if p.returncode or d.get("status")=="error": raise RuntimeError("Fallo operativo del motor: "+str(d.get("message",err))[:1000])
        return d
    def fingerprint(self):
        m=self.root/"knowledge/games/rol/cultos-innombrables/juego.json"
        p=subprocess.run(["git","-C",str(self.root),"rev-parse","HEAD"],capture_output=True,timeout=5,shell=False)
        return {"root":str(self.root),"revision":p.stdout.decode("ascii",errors="replace").strip() if p.returncode==0 else None,"manifest_sha256":digest(m) if m.is_file() else None,"captured_at":now()}
    def fixed(self,action):
        common=["--game","cultos-innombrables","--edition","unknown","--mode","rol"]
        if action=="status": return self.run(["games","status",*common,"--check-hashes"])
        if action=="inspect": return self.run(["sources","inspect","--game","cultos-innombrables"])
        raise ValueError("Acción no permitida")

def cmd_rules(a):
    b=RulesBridge()
    if a.rules_action in ("status","inspect"): e=b.fixed(a.rules_action)
    elif a.rules_action=="search":
        if not a.query.strip(): raise ValueError("Consulta vacía")
        e=b.run(["rules","search","--game","cultos-innombrables","--edition","unknown","--mode","rol","--limit",str(min(a.limit,12)),a.query])
    else:
        if a.page<1 or a.offset<0 or a.limit<1: raise ValueError("Página, offset o límite inválido")
        e=b.run(["sources","read","--game","cultos-innombrables","--edition","unknown","--mode","rol","--source",a.source,"--page",str(a.page),"--offset",str(a.offset),"--limit",str(min(a.limit,MAX_READ))])
    s=e.get("status","unknown")
    status="evidence_insufficient" if s=="evidence_insufficient" else "conflicting_or_unverified" if s in ("integrity_warning","incomplete","warning") else "evidence_retrieved" if s in ("available","ok","evidence_retrieved") else "unknown_status"
    return {"status":status,"system":"cultos-innombrables","edition":"unknown","mode":"rol","engine":b.fingerprint(),"engine_status":s,"evidence":e,"interpretation":"pending_game_master_review" if status=="evidence_retrieved" else None,"notice":"Integridad de cita no demuestra pertinencia; interpretar pasaje y límites."}

def cmd_doctor(_):
    checks=[{"check":"required_file","path":p,"ok":(ROOT/p).is_file()} for p in ("AGENTS.md","README.md","sistemas/cultos-innombrables/sistema.md")]
    c=config(); checks.append({"check":"engine_configured","ok":bool(os.environ.get("AVENTURAS_ENGINE_ROOT") or c.get("engine_root"))})
    try: import fitz; pdf=True
    except ImportError: pdf=False
    checks.append({"check":"pdf_dependency","ok":pdf,"optional":True})
    cat=ROOT/"sistemas/cultos-innombrables/fuentes/catalogo.json"
    if cat.exists():
        for s in read(cat,{}).get("sources",[]):
            p=ROOT/s.get("extraction_path",""); checks.append({"check":"source_hash","id":s.get("id"),"ok":p.is_file() and digest(p)==s.get("extraction_sha256")})
    return {"status":"ok" if all(x["ok"] or x.get("optional") for x in checks) else "needs_attention","checks":checks}

def cmd_import(a):
    source=a.pdf.expanduser().resolve(strict=True)
    if source.suffix.lower()!=".pdf": raise ValueError("Se requiere PDF")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}",a.system): raise ValueError("El id del sistema debe contener letras minúsculas, números o guiones")
    try: import fitz
    except ImportError as e: raise RuntimeError("Extracción necesita PyMuPDF") from e
    h=digest(source); title=a.title or source.stem; system=a.system
    d=Path("sistemas")/system/"fuentes"
    if a.kind=="adventure": d/=Path("aventuras")/slug(a.adventure or source.stem)
    original=ROOT/d/"originales"/(h[:16]+"-"+source.name)
    extraction=ROOT/d/"extracciones"/(h[:16]+".json")
    cp=ROOT/"sistemas"/system/"fuentes/catalogo.json"
    cat=read(cp,{"schema_version":1,"system":system,"sources":[]})
    old=next((x for x in cat["sources"] if x.get("sha256")==h),None)
    if old: return {"status":"already_registered","source":old}
    original.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,original)
    if digest(original)!=h: original.unlink(missing_ok=True); raise RuntimeError("El original copiado no conserva el hash")
    with fitz.open(original) as doc:
        pages=[]
        for i,p in enumerate(doc,1):
            t=p.get_text("text")
            blocks=[{"bbox":[round(x,2) for x in x[:4]],"text":x[4]} for x in p.get_text("blocks") if len(x)>4 and str(x[4]).strip()]
            pages.append({"page_pdf":i,"page_label":p.get_label(),"text":t,"method":"embedded_text","confidence":None,"page_size_pt":[p.rect.width,p.rect.height],"blocks":blocks,"text_characters":len(t),"review":"unreviewed"})
    data={"schema_version":1,"source":{"title":title,"original_filename":source.name,"sha256":h,"pages":len(pages),"bytes":source.stat().st_size,"tool":"PyMuPDF "+fitz.VersionBind,"extracted_at":now()},"pages":pages}
    write(extraction,data)
    rec={"id":"src-"+h[:12],"title":title,"kind":a.kind,"system":system,"authority":a.authority,"language":a.language,"edition":a.edition,"version":a.version,"sha256":h,"bytes":source.stat().st_size,"pages":len(pages),"original_path":original.relative_to(ROOT).as_posix(),"extraction_path":extraction.relative_to(ROOT).as_posix(),"extraction_sha256":digest(extraction),"tool":"PyMuPDF "+fitz.VersionBind,"status":"extracted","reviewed_pages":[],"ingested_at":now()}
    cat["sources"].append(rec); write(cp,cat)
    return {"status":"extracted","source":rec,"coverage":{"expected":len(pages),"extracted":len(pages),"empty_pages":[p["page_pdf"] for p in pages if not p["text"].strip()],"source_hash_verified":digest(original)==h}}

def source_fingerprints():
    fingerprints=[]
    for cp in sorted((ROOT/"sistemas").rglob("catalogo.json")):
        fp={"catalog":cp.relative_to(ROOT).as_posix(),"catalog_sha256":digest(cp),"sources":[]}
        for s in read(cp,{}).get("sources",[]):
            p=ROOT/s.get("extraction_path","")
            if p.is_file(): fp["sources"].append({"id":s["id"],"path":p.relative_to(ROOT).as_posix(),"sha256":digest(p)})
        fingerprints.append(fp)
    return fingerprints

def cmd_index(_):
    rows=[]
    for cp in sorted((ROOT/"sistemas").rglob("catalogo.json")):
        for s in read(cp,{}).get("sources",[]):
            p=ROOT/s.get("extraction_path","")
            if p.is_file():
                for page in read(p,{}).get("pages",[]):
                    if page.get("text","").strip(): rows.append({"system":s["system"],"source_id":s["id"],"title":s["title"],"authority":s["authority"],"page_pdf":page["page_pdf"],"text":page["text"]})
    fingerprints=source_fingerprints()
    p=ROOT/".cache/source-index.json"; write(p,{"schema_version":1,"built_at":now(),"fingerprints":fingerprints,"records":rows})
    return {"status":"ok","records":len(rows),"path":str(p)}

def cmd_search(a):
    q=[x.casefold() for x in re.findall(r"[\wáéíóúüñ]+",a.query) if len(x)>1]
    if not q: raise ValueError("Consulta vacía")
    index=ROOT/".cache/source-index.json"
    cache=read(index,{})
    if not cache or cache.get("fingerprints")!=source_fingerprints():
        cmd_index(None); cache=read(index,{})
    records=cache["records"]
    hits=[]
    for r in records:
        text=r["text"].casefold(); score=sum(text.count(term) for term in q)
        if score: hits.append((score,r))
    hits.sort(key=lambda x:(-x[0],x[1]["source_id"],x[1]["page_pdf"]))
    if not 1<=a.limit<=25: raise ValueError("El límite de resultados debe estar entre 1 y 25")
    return {"status":"evidence_retrieved" if hits else "evidence_insufficient","query":a.query,"results":[{"score":n,**{**r,"text":r["text"][:1200]}} for n,r in hits[:a.limit]]}

def world_dir(): return ROOT/"sistemas/cultos-innombrables/universos/principal/campanas/principal"
def cmd_session(a):
    notes=a.session/"notes.md"
    if not notes.is_file(): raise FileNotFoundError(notes)
    raw=notes.read_text(encoding="utf-8"); out=a.session/"chronicle-draft.md"
    if out.exists() and not a.replace: raise FileExistsError(out)
    out.write_text("# Crónica borrador "+a.session.name+"\n\n> BORRADOR. No confirma inferencias ni actualiza el Metamundo.\n\n## Notas originales\n\n"+raw+"\n\n## Revisar con el DJ\n\n- Separar hechos observados, interpretaciones y planes.\n- Confirmar fechas, identidades, decisiones y conocimiento.\n- Registrar pistas descubiertas y sus consecuencias.\n",encoding="utf-8")
    proposal=a.session/"world-proposals.json"
    if not proposal.exists(): write(proposal,{"schema_version":1,"session":a.session.name,"status":"draft","requires_approval":True,"claims":[]})
    return {"status":"drafted","chronicle":str(out),"proposals":str(proposal),"notes_sha256":hashlib.sha256(raw.encode()).hexdigest()}
def cmd_world_propose(a):
    p=read(a.file)
    if not isinstance(p,dict) or not isinstance(p.get("claims"),list): raise ValueError("Se requiere JSON con claims")
    p.update({"schema_version":1,"status":"proposed","requires_approval":True,"proposed_at":now()})
    out=world_dir()/"proposals"/(slug(a.id)+".json")
    if out.exists(): raise FileExistsError(out)
    write(out,p); return {"status":"proposed","path":str(out),"applied":False}
def cmd_world_approve(a):
    pth=world_dir()/"proposals"/(slug(a.id)+".json"); p=read(pth)
    if not p or p.get("status")!="proposed": raise ValueError("No hay propuesta pendiente")
    claims=[]; d=world_dir()/"claims"
    for i,c in enumerate(p["claims"],1):
        if not isinstance(c,dict): raise ValueError("Afirmación debe ser objeto")
        cid=c.get("id") or f"{a.id}-{i:03d}"; dest=d/(slug(cid)+".json")
        if dest.exists(): raise FileExistsError(dest)
        c.update({"id":cid,"editorial_status":"approved","occurrence_status":c.get("occurrence_status","unknown"),"approval":{"proposal":a.id,"approved_at":now()}})
        claims.append((dest,c))
    for dest,c in claims: write(dest,c)
    p.update({"status":"approved","approved_at":now()}); write(pth,p)
    return {"status":"approved","records":[str(x[0]) for x in claims]}
def cmd_world_validate(_):
    errors=[]; seen=set()
    for f in world_dir().rglob("*.json"):
        if "proposals" in f.parts: continue
        d=read(f); cid=d.get("id")
        if not cid or cid in seen: errors.append("ID ausente o duplicado: "+str(f))
        seen.add(cid)
        if d.get("editorial_status")!="approved": errors.append("Registro sin aprobación: "+str(f))
        if d.get("occurrence_status")=="occurred" and not d.get("session"): errors.append("Hecho ocurrido sin sesión: "+str(f))
    return {"status":"ok" if not errors else "needs_attention","records":len(seen),"errors":errors}
def cmd_audit(_):
    errors=cmd_world_validate(None)["errors"]
    for cp in (ROOT/"sistemas").rglob("catalogo.json"):
        for s in read(cp,{}).get("sources",[]):
            for key,hashkey in (("original_path","sha256"),("extraction_path","extraction_sha256")):
                p=ROOT/s.get(key,"")
                if not p.is_file() or digest(p)!=s.get(hashkey): errors.append("Hash o archivo incorrecto: "+s.get("id",""))
            p=ROOT/s.get("extraction_path","")
            if p.is_file() and len(read(p,{}).get("pages",[]))!=s.get("pages"): errors.append("Cobertura incompleta: "+s["id"])
    return {"status":"ok" if not errors else "needs_attention","errors":errors}
def cmd_export(a):
    selected=[]
    for name in a.files:
        r=Path(name)
        if r.is_absolute() or ".." in r.parts or r.suffix.lower()!=".md": raise ValueError("Ruta no permitida: "+name)
        p=(ROOT/r).resolve(strict=True)
        if not p.is_relative_to(ROOT.resolve()) or any(x.casefold() in {"gm","private","proposals","claims"} for x in r.parts): raise ValueError("Ruta privada: "+name)
        t=p.read_text(encoding="utf-8")
        if re.search(r"(?im)^\s*(secreto|spoiler|solo dj|solo director|gm-only)\s*:",t): raise ValueError("Marcador privado: "+name)
        selected.append((r,p,digest(p)))
    dest=ROOT/"exportaciones/jugadores"/slug(a.batch)
    if dest.exists(): raise FileExistsError(dest)
    dest.mkdir(parents=True); files=[]
    for r,p,h in selected:
        target=dest/r.name; shutil.copyfile(p,target); files.append({"file":r.as_posix(),"sha256":h,"exported_as":target.name})
    write(dest/"delivery-manifest.json",{"batch":a.batch,"created_at":now(),"approval":a.approval,"files":files})
    return {"status":"exported","path":str(dest),"files":len(files)}

def parser():
    p=argparse.ArgumentParser(prog="rpg"); c=p.add_subparsers(dest="command",required=True)
    c.add_parser("doctor").set_defaults(func=cmd_doctor); c.add_parser("audit").set_defaults(func=cmd_audit); c.add_parser("index").set_defaults(func=cmd_index)
    x=c.add_parser("search"); x.add_argument("query"); x.add_argument("--limit",type=int,default=5); x.set_defaults(func=cmd_search)
    s=c.add_parser("sources").add_subparsers(dest="sources_action",required=True); i=s.add_parser("import"); i.add_argument("pdf",type=Path); i.add_argument("--system",default="cultos-innombrables"); i.add_argument("--kind",choices=["adventure","rulebook","handout","reference"],default="adventure"); i.add_argument("--adventure",default=""); i.add_argument("--title"); i.add_argument("--authority",default="user_supplied"); i.add_argument("--language",default="es"); i.add_argument("--edition",default="unknown"); i.add_argument("--version",default="unknown"); i.set_defaults(func=cmd_import)
    r=c.add_parser("rules").add_subparsers(dest="rules_action",required=True); r.add_parser("status").set_defaults(func=cmd_rules); r.add_parser("inspect").set_defaults(func=cmd_rules)
    q=r.add_parser("search"); q.add_argument("query"); q.add_argument("--limit",type=int,default=6); q.set_defaults(func=cmd_rules)
    rd=r.add_parser("read"); rd.add_argument("--source",default="manual-es"); rd.add_argument("--page",required=True,type=int); rd.add_argument("--offset",default=0,type=int); rd.add_argument("--limit",default=MAX_READ,type=int); rd.set_defaults(func=cmd_rules)
    s=c.add_parser("session").add_subparsers(dest="session_action",required=True); x=s.add_parser("process"); x.add_argument("session",type=Path); x.add_argument("--replace",action="store_true"); x.set_defaults(func=cmd_session)
    w=c.add_parser("world").add_subparsers(dest="world_action",required=True); x=w.add_parser("propose"); x.add_argument("file",type=Path); x.add_argument("--id",required=True); x.set_defaults(func=cmd_world_propose); x=w.add_parser("approve"); x.add_argument("--id",required=True); x.set_defaults(func=cmd_world_approve); w.add_parser("validate").set_defaults(func=cmd_world_validate)
    x=c.add_parser("export").add_subparsers(dest="export_action",required=True).add_parser("players"); x.add_argument("--batch",required=True); x.add_argument("--approval",required=True); x.add_argument("files",nargs="+"); x.set_defaults(func=cmd_export)
    return p
def main(argv=None):
    if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8",errors="replace")
    if hasattr(sys.stderr,"reconfigure"): sys.stderr.reconfigure(encoding="utf-8",errors="replace")
    a=parser().parse_args(argv)
    try:
        d=a.func(a); print(json.dumps(d,ensure_ascii=False,indent=2))
        return 1 if d.get("status") in {"needs_attention","evidence_insufficient","conflicting_or_unverified"} else 0
    except (OSError,ValueError,RuntimeError) as e:
        print(json.dumps({"status":"operational_error","error":str(e)},ensure_ascii=False),file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
