#!/usr/bin/env python3
from pathlib import Path
import re,sys
root=Path(sys.argv[1]); errors=[]; warnings=[]
if not root.exists(): print("ERROR: path not found"); raise SystemExit(1)
secret_patterns=[re.compile(r"postgres(?:ql)?://[^\s:@]+:[^\s@]+@",re.I),re.compile(r"mongodb(?:\+srv)?://[^\s:@]+:[^\s@]+@",re.I),re.compile(r"password\s*[=:]\s*[^<\s]+",re.I)]
for p in root.rglob("*"):
 if not p.is_file() or p.stat().st_size>2_000_000: continue
 try:t=p.read_text(errors="ignore")
 except:continue
 if any(x.search(t) for x in secret_patterns): errors.append(f"credential-like value: {p}")
 if ("TO"+"DO") in t or ("CHANGE"+"_ME") in t: warnings.append(f"unresolved placeholder: {p}")
for p in root.rglob("*.sql"):
 t=p.read_text(errors="ignore").lower()
 if re.search(r"\bdrop\s+(table|column)\b|\btruncate\b",t): warnings.append(f"destructive SQL requires review: {p}")
print(f"errors={len(errors)} warnings={len(warnings)}")
for x in errors: print("ERROR:",x)
for x in warnings: print("WARNING:",x)
raise SystemExit(1 if errors else 0)
