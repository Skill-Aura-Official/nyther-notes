import unittest
from contextlib import closing
from tempfile import TemporaryDirectory
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from nyther import Notes


class TestNotes(unittest.TestCase):
    def setUp(self):
        self.n = Notes(":memory:")
        self.addCleanup(self.n.close)

    def test_duplicate(self):
        self.assertTrue(self.n.add("r", "Café", "original"))
        self.assertFalse(self.n.add("r", " CAFE\u0301 ", "other"))
        self.assertEqual(self.n.read("r", "café"), "original")

    def test_scopes(self):
        self.n.add("Ada", "todo", "one")
        self.assertIsNone(self.n.read("ada", "todo"))
        self.assertTrue(self.n.add("ada", "todo", "two"))
        self.assertEqual(self.n.read("Ada", "todo"), "one")

    def test_punctuation(self):
        self.n.add("r", "Jean's ? list", "50% complete")
        self.assertEqual(self.n.read("r", "jean's ? list"), "50% complete")

    def test_validation(self):
        for args in [("", "a", "b"), ("r", None, "b"), ("r","  ","x"),
                     ("r","a"*81,"v"), ("r","b","x"*4097), ("r","key"," ")]:
            self.assertRaises(ValueError, self.n.add, *args)

    def test_concurrent_persistence(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.db"
            def insert(i):
                with closing(Notes(path)) as db:
                    return db.add("room", "topic", str(i))
            with ThreadPoolExecutor(4) as workers:
                results = list(workers.map(insert, range(12)))
            self.assertEqual(sum(results), 1)
            with closing(Notes(path)) as db:
                self.assertEqual(db.read("room", "topic"), str(results.index(True)))
