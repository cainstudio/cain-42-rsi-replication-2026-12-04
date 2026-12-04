#!/usr/bin/env python3
import json,sys
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    f=[]; r=json.loads((H/"REPORT.json").read_text())
    if r["total"]!=6: f.append("total")
    if r["passed"]!=6: f.append("passed")
    for x in r["repos"]:
        if not x.get("clone") or x.get("exit")!=0: f.append(x["repo"])
        if not x.get("sha"): f.append(x["repo"]+" sha")
    print(json.dumps({"passed":r["passed"],"total":r["total"],"repos":[x["repo"] for x in r["repos"]],"fails":f},indent=1))
    print("PASS" if not f else "FAIL"); return 0 if not f else 1
if __name__=="__main__": sys.exit(main())
