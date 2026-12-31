import unittest,sys,tempfile,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
import agency
class Tests(unittest.TestCase):
 def test_integrity(self): self.assertEqual(agency.verify(),[])
 def test_route(self):
  self.assertEqual(agency.route('seo-audit')[0]['id'],'seo-audit')
  self.assertTrue(all(r['group']=='geo' for r in agency.route('geo')))
 def test_missing(self):
  s=agency.score([{'id':'a','weight':2,'status':'pass','evidence':'observed'},{'id':'b','weight':2,'status':'missing'}])
  self.assertEqual((s['observed_score'],s['coverage'],s['lower_bound'],s['upper_bound']),(100,50,50,100))
 def test_unknown(self):
  self.assertIsNone(agency.score([{'id':'a','weight':1,'status':'missing'}])['observed_score'])
 def test_evidence(self):
  with self.assertRaises(ValueError):agency.score([{'id':'a','weight':1,'status':'pass'}])
 def test_client_paths(self):
  for id in ['../../escape','CLIENT','a/b','']:
   with self.assertRaises(ValueError):agency.client_dir(id)
if __name__=='__main__':unittest.main()
