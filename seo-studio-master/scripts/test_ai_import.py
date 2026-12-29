import unittest
from ai_import import process, normalize
class Tests(unittest.TestCase):
 def test_normalize_dedup(self):
  r=process({'schema_version':'1.0','observations':[{'prompt':'x','status':'observed','source':'fixture','observed_at':'2026-11-02','citations':['https://example.com/a?utm_x=1','https://example.com/a#x']}]})
  self.assertEqual(r['observations'][0]['citations'],['https://example.com/a']); self.assertEqual(r['gate'],'PASS')
 def test_hypothesis_blocked(self):
  self.assertEqual(process({'schema_version':'1.0','observations':[{'prompt':'x','status':'inferred'}]})['gate'],'BLOCKED')
 def test_missing_evidence(self):
  with self.assertRaises(ValueError): process({'schema_version':'1.0','observations':[{'prompt':'x','status':'observed'}]})
 def test_unsafe_url(self):
  with self.assertRaises(ValueError): normalize('javascript:alert(1)')
 def test_invalid_shape(self):
  with self.assertRaises(ValueError): process({'schema_version':'1.0','observations':{}})
if __name__=='__main__': unittest.main()
