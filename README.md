<picture><source media="(max-width: 680px)" srcset="assets/cover-mobile.svg"><img src="assets/cover.svg" alt="Nyther Notes — Save once. Keep the original." width="100%"></picture>

# Nyther Notes

Save named notes in SQLite. Concurrent requests can compete for one name without silently replacing the original.

**Python 3.10+** · Standard library only · Runs offline

## Run locally

From the repository root, run the tests and example.

```sh
python -B -m unittest -v
python -B example.py
```

## Example

```python
from contextlib import closing
from nyther import Notes

with closing(Notes(":memory:")) as db:
    assert db.add("team", "Steps", "Run tests")
    assert not db.add("team", " steps ", "Overwrite")
    assert db.read("team", "steps") == "Run tests"
    assert db.read("other", "steps") is None
```

SQLite enforces a unique scope and name together. Scope IDs are exact. Names are trimmed, case-folded and normalized to NFC. A duplicate returns `False`. Use one connection per thread.

## Operational limits

Use an application-owned path with private permissions. SQLite stores plain text. The caller must authenticate users and choose allowed scopes. An in-memory database closes with its connection.

## First contribution

**Add a bounded list of names for one scope.** Return only names in stable order. Cap each page at 50. Include tests for identical names in separate scopes and an empty last page.

[Contribution guide](CONTRIBUTING.md) · [Security reports](SECURITY.md)
