from pathlib import Path
import json, sys
def load(p): return json.loads(Path(p).read_text())
def fail(msg): print(f"ERROR: {msg}"); return 1
def ok(msg): print(msg); return 0

def main():
 d=load(sys.argv[1]); req=["name","classification","preconditions","phases","validation","rollback_or_rollforward","monitoring","approvals"]; missing=[k for k in req if k not in d]
 if missing:return fail("missing sections: "+", ".join(missing))
 for i,p in enumerate(d.get("phases",[])):
  for k in ["name","actions","lock_risk","stop_conditions"]:
   if k not in p:return fail(f"phase {i} missing {k}")
 if d.get("classification") in ["breaking","destructive"] and len(d.get("approvals",[]))<2:return fail("breaking/destructive migration requires at least two approvals")
 return ok("Migration plan validation passed")
if __name__=="__main__": raise SystemExit(main())
