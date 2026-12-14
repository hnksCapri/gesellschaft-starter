from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from tools.check_links import check

class Links(TestCase):
    def test_demo_vault(self):
        self.assertEqual(check(Path("vault")), [])

    def test_missing_and_outside_note(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "vault"
            root.mkdir()
            (Path(tmp) / "outside.md").touch()
            (root / "Home.md").write_text(
                "[missing](missing.md) [outside](../outside.md) "
                "[external](https://example.com/note.md)",
                encoding="utf-8",
            )
            self.assertEqual(len(check(root)), 2)
