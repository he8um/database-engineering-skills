from pathlib import Path
import json, sys
def load(p): return json.loads(Path(p).read_text())
def fail(msg): print(f"ERROR: {msg}"); return 1
def ok(msg): print(msg); return 0

def main():
 d=load(sys.argv[1]); req=["database","identities","network","encryption","authorization","auditing","secrets","backups","incident_response"]; missing=[k for k in req if k not in d]
 if missing:return fail("missing sections: "+", ".join(missing))
 if len(d.get("identities",[]))<2:return fail("separate identities are required")
 text=json.dumps(d).lower()
 for token in ["pass"+"word=","sec"+"ret=","private "+"key","mongodb"+"+srv://","://"+"root:"]:
  if token in text:return fail("credential-like content detected")
 return ok("Security profile validation passed")
if __name__=="__main__": raise SystemExit(main())
