import json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class T(unittest.TestCase):
 def invoke(self,script,file): return subprocess.run([sys.executable,str(ROOT/'database-engineering-skills/scripts'/script),str(file)],capture_output=True,text=True)
 def test_blueprint(self): self.assertEqual(self.invoke('validate_database_blueprint.py',ROOT/'examples/database-blueprint.json').returncode,0)
 def test_security(self): self.assertEqual(self.invoke('validate_security_profile.py',ROOT/'examples/database-security-profile.json').returncode,0)
 def test_migration(self): self.assertEqual(self.invoke('validate_migration_plan.py',ROOT/'examples/migration-plan.json').returncode,0)
 def test_safe_sql(self): self.assertEqual(self.invoke('detect_destructive_migration.py',ROOT/'examples/schema.sql').returncode,0)
 def test_destructive_sql(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'x.sql'; p.write_text('DROP TABLE users;')
   self.assertEqual(self.invoke('detect_destructive_migration.py',p).returncode,2)
if __name__=='__main__': unittest.main()
