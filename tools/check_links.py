"""Validate simple Markdown links to notes inside a vault."""
import re
import sys
from pathlib import Path

LINK = re.compile(r"!?\[[^\]\n]+\]\(([^()\s]+\.md)(?:#[^\s()]*)?\)")
SCHEME = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)")

def check(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for note in sorted(root.rglob("*.md")):
        if not note.resolve().is_relative_to(root):
            errors.append(f"{note.relative_to(root)}: note outside vault")
            continue
        for link in LINK.findall(note.read_text(encoding="utf-8")):
            if SCHEME.match(link):
                continue
            target = (note.parent / link).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                errors.append(f"{note.relative_to(root)}: invalid link {link}")
    return errors

if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit("Usage: python tools/check_links.py VAULT_DIRECTORY")
    failures = check(Path(sys.argv[1]))
    if failures:
        sys.exit("\n".join(failures))
    print("Checked vault: no broken supported note links.")
