import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / 'skills/diagram/scripts/render.py'


def graph(**changes):
    return {
        'conclusion': 'Keep it',
        'nodes': [
            {'id': 'q', 'kind': 'question', 'text': 'Keep it?'},
            {'id': 'no', 'kind': 'rejected', 'text': 'Drop it'},
        ],
        'edges': [{'from': 'q', 'to': 'no'}],
        **changes,
    }


class RenderDiagramTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name) / 'diagram.html'

    def run_script(self, data):
        return subprocess.run(
            [sys.executable, str(SCRIPT), '--out', str(self.out)],
            input=json.dumps(data), capture_output=True, text=True, encoding='utf-8',
        )

    def render(self, data):
        result = self.run_script(data)
        self.assertEqual(result.returncode, 0, result.stderr)
        return self.out.read_text(encoding='utf-8')

    def assert_rejected(self, data, message):
        result = self.run_script(data)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertFalse(self.out.exists())

    def test_rejected_option_without_reason_says_so(self):
        self.assertIn('Reason not stated', self.render(graph()))

    def test_text_cannot_inject_markup(self):
        nodes = graph()['nodes']
        nodes[0]['text'] = '</script><img src=x>"] --> evil'
        page = self.render(graph(conclusion='<img src=x>', nodes=nodes))
        self.assertNotIn('<img', page)
        self.assertEqual(page.count('</script>'), 2)
        self.assertNotIn('--> evil', page)

    def test_unknown_edge_target_fails(self):
        self.assert_rejected(graph(edges=[{'from': 'q', 'to': 'gone'}]), "unknown node 'gone'")

    def test_unknown_kind_fails(self):
        nodes = graph()['nodes']
        nodes[1]['kind'] = 'maybe'
        self.assert_rejected(graph(nodes=nodes), 'kind must be one of')

    def test_edge_into_assumption_fails(self):
        nodes = graph()['nodes']
        nodes[1]['kind'] = 'assumption'
        self.assert_rejected(graph(nodes=nodes), 'point it the other way')

    def test_too_many_nodes_fails(self):
        nodes = [{'id': str(i), 'kind': 'fact', 'text': 'x'} for i in range(16)]
        edges = [{'from': '0', 'to': str(i)} for i in range(1, 16)]
        self.assert_rejected(graph(nodes=nodes, edges=edges), 'the limit is 15')


if __name__ == '__main__':
    unittest.main()
