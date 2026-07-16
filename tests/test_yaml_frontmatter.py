import io,json,unittest
import yaml_frontmatter as y
class T(unittest.TestCase):
 def test_extract(self):
  self.assertEqual(y.extract(io.StringIO('---\ntitle: Hi\ntags: x\n---\n# body\n')),{'tags':'x','title':'Hi'})
  out,err=io.StringIO(),io.StringIO();self.assertEqual(y.main(['-','--format','json'],stdin=io.StringIO('---\na: 1\n---\n'),stdout=out,stderr=err),0);self.assertEqual(json.loads(out.getvalue()),{'a':'1'})
 def test_invalid(self):
  self.assertRaises(ValueError,y.extract,io.StringIO('---\na\n---\n'))
if __name__=='__main__':unittest.main()
