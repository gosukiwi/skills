import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

REPO = Path(__file__).resolve().parents[2]


@unittest.skipUnless(os.name == 'nt', 'PowerShell integration tests require Windows')
class PowerShellTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / 'repo'
        self.bin = self.repo / 'bin'
        self.bin.mkdir(parents=True)
        for name in ('install.ps1', 'update.ps1'):
            shutil.copy2(REPO / 'bin' / name, self.bin / name)
        self.skills = self.repo / 'skills'
        (self.skills / 'alpha').mkdir(parents=True)
        (self.skills / 'alpha/SKILL.md').write_text('alpha v1')
        (self.skills / 'alpha/references').mkdir()
        (self.skills / 'alpha/references/guide.md').write_text('guide v1')
        (self.skills / 'shared').mkdir()
        (self.skills / 'shared/delegation.md').write_text('shared')
        self.dest = self.root / 'destination'
        self.powershell = os.environ.get('SKILLS_TEST_POWERSHELL') or shutil.which('pwsh') or shutil.which('powershell')
        self.assertIsNotNone(self.powershell)

    def run_script(self, script, *args):
        result = subprocess.run(
            [self.powershell, '-NoProfile', '-ExecutionPolicy', 'Bypass',
             '-File', str(self.bin / script), *map(str, args)],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def test_default_copy_refreshes_and_prunes(self):
        self.run_script('install.ps1', '--dest', self.dest)
        target = self.dest / 'alpha/SKILL.md'
        self.assertEqual(target.read_text(), 'alpha v1')
        manifest = (self.dest / '.install-skills-manifest').read_text(encoding='utf-8-sig').splitlines()
        self.assertIn('alpha', manifest)

        target.write_text('local edit')
        self.run_script('install.ps1', '--dest', self.dest)
        self.assertEqual(target.read_text(), 'alpha v1')
        self.assertIn('refresh alpha', self.run_script('install.ps1', '--dest', self.dest))

        shutil.rmtree(self.skills / 'alpha')
        self.run_script('install.ps1', '--dest', self.dest)
        self.assertFalse((self.dest / 'alpha').exists())
        self.assertTrue((self.dest / 'shared/delegation.md').exists())

    def test_preserves_foreign_entries_and_force_replaces_them(self):
        self.dest.mkdir()
        (self.dest / 'alpha').mkdir()
        (self.dest / 'alpha/SKILL.md').write_text('mine')
        (self.dest / 'personal').write_text('keep me')
        self.run_script('install.ps1', '--dest', self.dest)
        self.assertEqual((self.dest / 'alpha/SKILL.md').read_text(), 'mine')
        self.run_script('install.ps1', '--dest', self.dest, '--force')
        self.assertEqual((self.dest / 'alpha/SKILL.md').read_text(), 'alpha v1')
        self.assertEqual((self.dest / 'personal').read_text(), 'keep me')

    def test_dest_equals_and_opt_in_link(self):
        probe = self.root / 'probe'
        target = self.skills / 'alpha'
        try:
            result = subprocess.run(
                [self.powershell, '-NoProfile', '-Command',
                 "New-Item -ItemType SymbolicLink -Path '%s' -Target '%s' | Out-Null" % (probe, target)],
                capture_output=True, text=True,
            )
        except Exception:
            self.skipTest('Symbolic links are not available for this user')
        if result.returncode != 0:
            self.skipTest('Symbolic links are not available for this user')
        self.addCleanup(lambda: probe.unlink(missing_ok=True))
        self.run_script('install.ps1', f'--dest={self.dest}', '--link')
        installed = self.dest / 'alpha'
        self.assertTrue(installed.is_symlink())
        self.assertEqual(installed.resolve(), (self.skills / 'alpha').resolve())

    def test_help_and_invalid_options(self):
        self.assertIn('--link', self.run_script('install.ps1', '--help'))
        result = subprocess.run(
            [self.powershell, '-NoProfile', '-File', str(self.bin / 'install.ps1'), '--bogus'],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Unknown option', result.stderr)
        result = subprocess.run(
            [self.powershell, '-NoProfile', '-File', str(self.bin / 'install.ps1'), '--copy', '--link'],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)

    def test_update_changes_only_content_and_prunes_upstream_deletions(self):
        source_dir = self.skills / 'upstream'
        source_dir.mkdir()
        source_json = {'repo': 'https://github.com/owner/repo/blob/main/skills/upstream/SKILL.md'}
        (source_dir / 'source.json').write_text(json.dumps(source_json))
        (source_dir / 'SKILL.md').write_text('old')
        (source_dir / 'obsolete.txt').write_text('remove me')
        files = {
            'skills/upstream/SKILL.md': 'new',
            'skills/upstream/references/guide.md': 'new guide',
        }

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path.startswith('/repos/owner/repo/git/trees/main'):
                    body = json.dumps({'truncated': False, 'tree': [
                        {'type': 'blob', 'path': path} for path in files
                    ]}).encode()
                    content_type = 'application/json'
                else:
                    relative = self.path.split('/skills/upstream/', 1)[1]
                    body = files['skills/upstream/' + relative].encode()
                    content_type = 'application/octet-stream'
                self.send_response(200)
                self.send_header('Content-Type', content_type)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f'http://127.0.0.1:{server.server_port}'
            args = ('-SkillsDir', self.skills, '-ApiRoot', base, '-RawRoot', base)
            output = self.run_script('update.ps1', *args)
            self.assertIn('updated   SKILL.md', output)
            self.assertEqual((source_dir / 'SKILL.md').read_text(), 'new')
            self.assertEqual((source_dir / 'references/guide.md').read_text(), 'new guide')
            self.assertFalse((source_dir / 'obsolete.txt').exists())
            self.assertEqual(json.loads((source_dir / 'source.json').read_text()), source_json)

            before = (source_dir / 'SKILL.md').stat().st_mtime_ns
            self.assertIn('unchanged SKILL.md', self.run_script('update.ps1', *args))
            self.assertEqual((source_dir / 'SKILL.md').stat().st_mtime_ns, before)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == '__main__':
    unittest.main()
