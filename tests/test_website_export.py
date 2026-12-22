"""Validate completeness and non-mutating checks across the website boundary."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from catalog import load_catalog, readme_block, status_document
from export_website import document


class WebsiteExportTests(unittest.TestCase):
    def test_export_covers_catalog_and_preserves_scope(self):
        catalog = load_catalog()
        result = json.loads(document(catalog))
        self.assertEqual(len(result['projects']), len(catalog['projects']))
        for source, exported in zip(catalog['projects'], result['projects']):
            self.assertEqual(exported['guide']['scope'], source['guide']['scope'])
            self.assertTrue(exported['start_url'].startswith('https://github.com/'))
        self.assertEqual(result["featured"][:3],["agentic-asic","lif-spiking-core","cuda-gemm-optimization"])

    def test_public_labels_identify_the_artifact_on_both_surfaces(self):
        catalog = load_catalog()
        entries = json.loads(document(catalog))['projects']
        labels = {p['path']: p['status_label'] for p in entries}
        for project in ('cim-bit-serial-pe', 'tiny-tpu-systolic-array'):
            self.assertEqual(labels[project], 'Executable reference model')
        self.assertEqual(labels['cuda-memory-benchmark'], 'Measured benchmark')
        self.assertEqual(labels['parallel-computing-lab'], 'Tested implementation')
        self.assertEqual(labels['lif-spiking-core'], 'RTL simulation')
        self.assertEqual(labels['hw-ml-tutorials'], 'Verification harness')
        self.assertEqual(labels['rust-systems-track'], 'Design proposal')
        for page in (readme_block(catalog), status_document(catalog)):
            rows = {line.split(']')[0][3:]: line for line in page.splitlines()
                    if line.startswith('| [')}
            for name, label in labels.items():
                self.assertIn(f'| {label} |', rows[name])
                self.assertNotIn('learning', label.lower())

    def test_plans_never_inherit_results_from_a_project_family(self):
        catalog = load_catalog()
        for project in catalog['projects']:
            project['status'] = 'planned'
        for row in json.loads(document(catalog))['projects']:
            self.assertIn(row['status_label'], ('Design proposal', 'Architecture proposal'))

    def test_check_accepts_json_formatting_and_leaves_drift_untouched(self):
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder)
            (site / '_config.yml').write_text('title: Preview\n')
            (site / '_data').mkdir()
            command = [sys.executable, str(ROOT / 'scripts/export_website.py'), '--website', str(site)]
            subprocess.run(command, check=True, capture_output=True)
            target = site / '_data/portfolio.json'
            data = json.loads(target.read_text())
            target.write_text(json.dumps(data))
            subprocess.run(command + ['--check'], check=True, capture_output=True)
            data['projects'][0]['description'] = 'incorrect description'
            target.write_text(json.dumps(data))
            before = target.read_bytes()
            result = subprocess.run(command + ['--check'], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(target.read_bytes(), before)
