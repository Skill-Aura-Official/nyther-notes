from contextlib import closing
from nyther import Notes

with closing(Notes(":memory:")) as db:
    assert db.add("team", "Steps", "Run tests")
    assert not db.add("team", " steps ", "Overwrite")
    assert db.read("team", "steps") == "Run tests"
    assert db.read("other", "steps") is None
