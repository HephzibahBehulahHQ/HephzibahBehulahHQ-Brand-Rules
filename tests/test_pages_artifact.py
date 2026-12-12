import importlib.util,tempfile,unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('stage_pages',ROOT/'scripts/stage_pages.py')
staging=importlib.util.module_from_spec(spec);spec.loader.exec_module(staging)
class PublicationBoundary(unittest.TestCase):
 def test_only_approved_site_files_are_published(self):
  with tempfile.TemporaryDirectory() as temp:
   target=Path(temp)/'public';staging.stage(target)
   self.assertEqual({p.name for p in target.iterdir()},{'standards','assets','index.html','CNAME'})
   self.assertEqual(len(list(target.rglob('*.html'))),len(list((ROOT/'standards').rglob('index.html')))+1)
   self.assertEqual((target/'CNAME').read_bytes(),(ROOT/'CNAME').read_bytes())
   self.assertFalse(any(p.name in ('AGENTS.md','source-manifest.json') for p in target.rglob('*')))
 def test_refuses_source_tree_destination(self):
  with self.assertRaises(ValueError):staging.stage(ROOT/'_site')

class NotebookIndependence(unittest.TestCase):
 def test_examples_do_not_require_central_repositories(self):
  for relative in ('product.config.json','examples/adigun-sps.config.json'):
   data=json.loads((ROOT/'hb-design-system/templates/universal-product'/relative).read_text())
   self.assertNotIn('references',data)
   self.assertFalse(data['guidance']['runtimeDependency'])
   self.assertFalse(data['guidance']['remoteImports'])
