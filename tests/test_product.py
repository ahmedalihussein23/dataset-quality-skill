import importlib.util, tempfile, unittest
from pathlib import Path
SCRIPT=Path(__file__).resolve().parents[1]/"skills/dataset-quality/scripts/profile_csv.py"
spec=importlib.util.spec_from_file_location("profile_csv",SCRIPT); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class Tests(unittest.TestCase):
 def test_profile_counts_without_emitting_values(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"x.csv"; p.write_text("id,v\n1,a\n1,a\n2,\n",encoding="utf-8"); r=m.profile(p); self.assertEqual(r["rows_scanned"],3); self.assertEqual(r["missing_cells"],1); self.assertEqual(r["duplicate_rows_after_first"],1); self.assertFalse(r["sample_values_emitted"])
