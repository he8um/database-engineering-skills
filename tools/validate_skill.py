#!/usr/bin/env python3
import re,sys,yaml
from pathlib import Path
p=Path(sys.argv[1]); f=p/'SKILL.md'
if not f.exists(): print('SKILL.md missing'); raise SystemExit(1)
t=f.read_text(); m=re.match(r'^---\n(.*?)\n---',t,re.S)
if not m: print('invalid frontmatter'); raise SystemExit(1)
d=yaml.safe_load(m.group(1))
if set(d)!={'name','description'} or d['name']!=p.name: print('invalid metadata'); raise SystemExit(1)
print('Skill validation passed')
