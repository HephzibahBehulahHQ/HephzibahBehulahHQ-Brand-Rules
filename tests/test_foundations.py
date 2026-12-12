import sys,unittest,hashlib,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import build_site,validate_foundations
class FoundationTests(unittest.TestCase):
 def test_complete_source_snapshots_and_links(self):self.assertEqual(validate_foundations.validate()['exactSourceFiles'],54)
 def test_safe_markup_and_protocols(self):
  s=build_site.markdown('<script>alert(1)</script>\n\n[bad](javascript:alert(1))\n\n```\n<img onerror=alert(1)>\n```',Path('hb-AI-policy/README.md'))
  self.assertNotIn('<script>',s);self.assertNotIn('href="javascript:',s);self.assertNotIn('<img ',s);self.assertIn('&lt;script&gt;',s)
 def test_tables_have_accessible_headers(self):
  s=build_site.markdown('| Topic | Rule |\n| --- | --- |\n| Canvas | 100% |',Path('hb-canvas-and-symbols/README.md'))
  self.assertIn('<table>',s);self.assertIn('<th scope="col">Topic</th>',s);self.assertIn('<td>100%</td>',s)
 def test_clean_routes_and_legacy_double_extension(self):
  self.assertEqual(build_site.route(Path('hb-canvas-and-symbols/README.md')),'/standards/hb-canvas-and-symbols/')
  self.assertNotIn('.md',build_site.route(Path('hb-canvas-and-symbols/elect canvas sheet prompt.md.md')))
 def test_snapshot_and_agent_instructions_not_deployed_as_docs(self):
  paths=[str(p) for p in build_site.outputs()]
  self.assertFalse(any(p.startswith('migration/') or 'source-snapshots' in p or p.endswith('/agents/index.html') for p in paths))
 def test_generated_pages_are_exact(self):
  for p,s in build_site.outputs().items():self.assertEqual((build_site.ROOT/p).read_text(),s,str(p))
 def test_real_navigation_configuration(self):
  head,footer=build_site.chrome();self.assertEqual(head.count('class="brand"'),5);self.assertEqual(footer.count('class="brand"'),5);self.assertIn('width="68" height="40"',head);self.assertIn('https://hephzibahbehulah.com/contact',footer)
if __name__=='__main__':unittest.main()
