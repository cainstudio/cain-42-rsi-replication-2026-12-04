#!/usr/bin/env python3
import json, subprocess, sys, tempfile
from pathlib import Path
H=Path(__file__).resolve().parent
REPOS=[
 ("cain-42-arc-scoring-bug","verify_offline.py"),
 ("cain-42-arc-results-ledger","verify_ledger.py"),
 ("cain-42-rsi-capacity","verify_offline.py"),
 ("cain-42-rsi-capacity-scaling","verify_offline.py"),
 ("cain-42-arc-near-miss","verify_offline.py"),
 ("cain-42-trinity-audits","verify_trinity.py"),
]
def main():
    out=[]
    for repo,ver in REPOS:
        d=Path(tempfile.mkdtemp())/repo
        cl=subprocess.run(["git","clone","--depth","1",f"https://github.com/cainstudio/{repo}.git",str(d)],capture_output=True,text=True,timeout=300)
        if cl.returncode!=0:
            out.append({"repo":repo,"clone":False,"error":cl.stderr[-300:]}); continue
        sha=subprocess.run(["git","rev-parse","HEAD"],cwd=d,capture_output=True,text=True).stdout.strip()
        r=subprocess.run([sys.executable,str(d/ver)],cwd=d,capture_output=True,text=True,timeout=900)
        out.append({"repo":repo,"clone":True,"sha":sha,"verifier":ver,"exit":r.returncode,
                    "tail":(r.stdout or r.stderr).strip().splitlines()[-2:]})
        print(repo,r.returncode,sha[:12],flush=True)
    rep={"schema":"cain42.replication.v1","repos":out,"passed":sum(1 for x in out if x.get("exit")==0),"total":len(out)}
    (H/"REPORT.json").write_text(json.dumps(rep,indent=1)); print(json.dumps(rep,indent=1))
    return 0 if rep["passed"]==rep["total"] else 1
if __name__=="__main__": sys.exit(main())
