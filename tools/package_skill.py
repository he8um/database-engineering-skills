#!/usr/bin/env python3
from pathlib import Path
import sys,zipfile
s=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2] if len(sys.argv)>2 else '.').resolve(); out.mkdir(parents=True,exist_ok=True); z=out/'skill.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
 for p in s.rglob('*'):
  if p.is_file(): f.write(p,p.relative_to(s.parent))
print(z)
