"""Unit tests using synthetic OOXML fixtures, not a visual/agent benchmark."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from finalize import finalize

P="http://schemas.openxmlformats.org/presentationml/2006/main"
A="http://schemas.openxmlformats.org/drawingml/2006/main"

class GateTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder=Path(self.tmp.name)
        (self.folder/"case.json").write_text('{"schema_version":1,"status":"preview"}')
        (self.folder/"index.html").write_text("<html><head><title>Case</title></head><body><script>void 0;</script></body></html>")

    def deck(self, note="Facilitate discussion", width=1600):
        with zipfile.ZipFile(self.folder/"slides.pptx","w") as z:
            z.writestr("[Content_Types].xml","<Types/>")
            z.writestr("_rels/.rels","<Relationships/>")
            z.writestr("ppt/presentation.xml",f'<p:presentation xmlns:p="{P}"><p:sldIdLst><p:sldId/></p:sldIdLst><p:sldSz cx="{width}" cy="900"/></p:presentation>')
            z.writestr("ppt/slides/slide1.xml",f'<p:sld xmlns:p="{P}" xmlns:a="{A}"><a:t>Decision</a:t></p:sld>')
            z.writestr("ppt/slides/_rels/slide1.xml.rels",'<Relationships><Relationship Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide" Target="../notesSlides/notesSlide1.xml"/></Relationships>')
            z.writestr("ppt/notesSlides/notesSlide1.xml",f'<p:notes xmlns:p="{P}" xmlns:a="{A}"><p:sp><p:ph type="body"/><a:t>{note}</a:t></p:sp></p:notes>')

    def test_pair_and_readonly(self):
        self.deck()
        result=finalize(self.folder)
        before=(self.folder/"case.json").read_bytes()
        self.assertEqual(result["slide_count"],1)
        self.assertEqual(finalize(self.folder,True),result)
        self.assertEqual((self.folder/"case.json").read_bytes(),before)
        self.assertEqual(json.loads(before)["status"],"preview")

    def test_missing_deck(self):
        with self.assertRaisesRegex(ValueError,"Missing"):
            finalize(self.folder)

    def test_empty_notes(self):
        self.deck(note="")
        with self.assertRaisesRegex(ValueError,"Empty speaker notes"):
            finalize(self.folder)

    def test_wrong_ratio(self):
        self.deck(width=1200)
        with self.assertRaisesRegex(ValueError,"16:9"):
            finalize(self.folder)

    def test_hash_drift(self):
        self.deck()
        finalize(self.folder)
        with (self.folder/"index.html").open("a") as f:
            f.write("<!-- changed -->")
        with self.assertRaisesRegex(ValueError,"metadata differs"):
            finalize(self.folder,True)

    def test_failure_does_not_change_manifest(self):
        self.deck(note="")
        original=(self.folder/"case.json").read_bytes()
        with self.assertRaises(ValueError):
            finalize(self.folder)
        self.assertEqual(original,(self.folder/"case.json").read_bytes())

if __name__=="__main__":
    unittest.main()
