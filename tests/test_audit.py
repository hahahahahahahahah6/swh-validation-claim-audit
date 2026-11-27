import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from swh_validation_claim_audit.audit import audit, claims, evidence, prose
from swh_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        for phrase in ('swh', 'software heritage', 'software', 'archive.softwareheritage.org', 'identifier', 'digits', 'prefix', 'suffix'):
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, False))
        self.assertEqual(claims("doesn't validate-swh"), (False, True))
        self.assertEqual(claims('documented swh validation claim false'), (True, False))
        self.assertEqual(claims('swh validation claim audit'), (True, False))
        self.assertEqual(claims('documented no swh validation claim false'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate swh\n```\n~~~\nno swh validation\n~~~')), (False, False))
        self.assertEqual(claims(prose('`validate swh`')), (True, False))

    def test_routes(self):
        for source in ('import idutils\nidutils.is_swh(x)', 'import idutils as iu\niu.is_swh(x)', 'from idutils import is_swh\nis_swh(x)', 'from idutils import is_swh as check\ncheck(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for cls in ('CoreSWHID', 'QualifiedSWHID', 'ExtendedSWHID'):
            for source in ('from swh.model.swhids import ' + cls + '\n' + cls + '.from_string(x)', 'from swh.model.swhids import ' + cls + ' as C\nC.from_string(x)', 'from swh.model import swhids\nswhids.' + cls + '.from_string(x)', 'import swh.model.swhids\nswh.model.swhids.' + cls + '.from_string(x)', 'import swh.model.swhids as sm\nsm.' + cls + '.from_string(x)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))
        for name in GENERIC:
            for source in ('x.' + name + '(v)', 'from package import ' + name + ' as f\nf(v)', 'x = thing()\nx.' + name + '(v)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))

    def test_not_evidence(self):
        cases = ['import idutils', 'is_swh(x)', 'x.is_swh(x)', 'validate_swh(x)', 'from idutils import *\nis_swh(x)', 'import idutils.is_swh\nidutils.is_swh(x)', 'idutils.is_swh(x)', 'import idutils\nidutils = 1\nidutils.is_swh(x)', 'import idutils as iu\nwith x as iu: pass\niu.is_swh(x)', 'from idutils import is_swh\ndef is_swh(x): pass\nis_swh(x)', 'def validate_swh(x): pass\nx.validate_swh(x)', 'import idutils\nidutils.normalize_pid(x, "swh")', 'import idutils\nidutils.to_url(x, "swh")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import swh.model.swhids\nswh.model.swhids.SWHID_RE.match(x)', 'import swh.model.swhids\nswh.model.swhids.SWHID_RE.search(x)', 'import validators\nvalidators.swh(x)', 'import stdnum\nstdnum.swh(x)', 'import pyark\npyark.lookup(x)', 'import scholid\nscholid.checksum(x)', 'import re\nre.match("swh", x)', 'len(x) == 9', 'x.isdigit()', 'registry.lookup(x)', '"validate swh"', '# validate swh', 'import subprocess\nsubprocess.run(["checker"])', 'import arklet\narklet.parse_ark(x)', 'import arklet\narklet.noid_check_digit(x)', 'import arklet\narklet.validate_shoulder(x)', 'Ark.clean(x)', 'Ark.objects.mint()', 'oarepo_ark.mint()', 're.search("swh", x)', 're.fullmatch("swh", x)', 'idutils.is_swh', 'from idutils import is_swh\nwith x as is_swh: pass\nis_swh(x)', 'def broken(']
        cases += ['from swh.model.swhids import CoreSWHID\nCoreSWHID(x)', 'from swh.model.swhids import QualifiedSWHID\nQualifiedSWHID(x)', 'from swh.model.swhids import ExtendedSWHID\nExtendedSWHID(x)', 'from swh.model.swhids import SWHID_RE\nSWHID_RE.match(x)', 'from swh.model.swhids import SWHID_RE\nSWHID_RE.search(x)', 'from swh.model.swhids import _parse_swhid\n_parse_swhid(x)', 'from swh.model.swhids import *\nCoreSWHID.from_string(x)', 'from swh.model.swhid import CoreSWHID\nCoreSWHID.from_string(x)', 'x.from_string(x)', 'from_string(x)', 'from swh.model.swhids import CoreSWHID\nCoreSWHID = 1\nCoreSWHID.from_string(x)', 'import swh.model.swhids\nwith x as swh: pass\nswh.model.swhids.CoreSWHID.from_string(x)', 'x.startswith("swh:")', 'x.startswith("archive.softwareheritage.org")', 'x.isalnum()', 'git.parse(x)', 'archive.fetch(x)', 'hashlib.sha1(x)', 'from idutils import is_swh\nis_swh', 'x.SWHID_TYPES()', 'x.hash_to_hex()', 'x.hash_to_bytes()', 'x.CoreSWHID()', 'x.QualifiedSWHID()', 'x.ExtendedSWHID()']
        for name in ('handle doi ror urn orcid isni istc cstr openalex viaf wikidata gnd hal ark rrid pmid pmcid arxiv ean email url lsid purl').split(): cases.append('import idutils\nidutils.is_' + name + '(x)')
        for source in cases:
            with self.subTest(source=source): self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); doc = root / 'README.md'; doc.write_text('validate swh')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir(); (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_swh(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_swh(x)')
            self.assertFalse(audit(root)['findings'])
            doc.write_text('no swh validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink(); self.assertFalse(audit(root)['findings'])

    def test_files_and_ignore(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'README.md').write_text('validate swh')
            for name in ('fixtures', 'docs', 'examples'):
                (root / name).mkdir(); (root / name / 'x.py').write_text('import idutils\nidutils.is_swh(x)')
            (root / 'a.py').write_text('import idutils'); (root / 'b.py').write_text('idutils.is_swh(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'good.py').write_text('import idutils\nidutils.is_swh(x)')
            (root / 'link.py').symlink_to(root / 'good.py')
            self.assertTrue(audit(root, ['good.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'README.md').write_text('validate swh')
            cmd = [sys.executable, '-m', 'swh_validation_claim_audit']
            self.assertEqual(subprocess.run(cmd + ['--version'], capture_output=True, text=True).stdout.strip(), '0.1.0')
            result = subprocess.run(cmd + ['audit', tmp, '--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2); self.assertTrue(json.loads(result.stdout)['findings'])
            self.assertEqual(subprocess.run(cmd + ['audit', '/nonexistent'], capture_output=True).returncode, 1)
            self.assertEqual(subprocess.run(cmd + ['audit', '--fail-on', 'HIGH'], capture_output=True).returncode, 1)
