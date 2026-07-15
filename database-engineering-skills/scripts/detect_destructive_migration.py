#!/usr/bin/env python3
from pathlib import Path
import re,sys
text=Path(sys.argv[1]).read_text().lower()
patterns={"drop table":r"\bdrop\s+table\b","drop column":r"\bdrop\s+column\b","truncate":r"\btruncate\b","delete without where":r"\bdelete\s+from\s+[\w.]+\s*;","type change":r"\balter\s+(?:table\s+)?[\w.]+.*\balter\s+column\b.*\btype\b"}
hits=[name for name,p in patterns.items() if re.search(p,text,re.S)]
if hits:
 print("DESTRUCTIVE_OR_RISKY: "+", ".join(hits)); raise SystemExit(2)
print("No obvious destructive migration pattern detected")
