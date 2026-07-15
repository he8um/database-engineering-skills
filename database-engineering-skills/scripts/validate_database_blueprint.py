from pathlib import Path
import json, sys
def load(p): return json.loads(Path(p).read_text())
def fail(msg): print(f"ERROR: {msg}"); return 1
def ok(msg): print(msg); return 0

def main():
 d=load(sys.argv[1]); req=["metadata","workload","technology_decision","data_model","security","reliability","operations","implementation"]; missing=[k for k in req if k not in d]
 if missing:return fail("missing sections: "+", ".join(missing))
 if not d["data_model"].get("invariants"):return fail("data_model.invariants must not be empty")
 if not d["security"].get("least_privilege"):return fail("least_privilege must be true")
 if not d["implementation"].get("rollback"):return fail("rollback must not be empty")
 return ok("Database blueprint validation passed")
if __name__=="__main__": raise SystemExit(main())
