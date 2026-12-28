"""Small synthetic examples that run without downloading NASA data."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from src.check_data import check_files


class TestSetup(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.table = self.folder / "edl_complete.tab"
        self.label = self.folder / "edl_complete.xml"

    def test_missing_files(self):
        self.assertEqual(len(check_files(self.folder)), 2)

    def test_basic_formats(self):
        self.table.write_text("0   100   4\n")
        self.label.write_text("<Product_Observational/>")
        self.assertEqual(check_files(self.folder), [])

    def test_empty_or_wrong_download(self):
        self.table.write_text("<html>Download error</html>")
        self.label.write_text("")
        self.assertEqual(len(check_files(self.folder)), 2)

    def test_bad_xml(self):
        self.table.write_text("1   2   3\n")
        self.label.write_text("<unfinished")
        self.assertEqual(len(check_files(self.folder)), 1)
