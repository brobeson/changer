"""Unit tests for the commits module."""

import changer_lib.commits

TEST_MESSAGE = """This is a sample commit

The commit doesn't do anything. It's just a test
example.

---
changer:
  breaking: false
  type: feature
  issue: 3
...
"""


def test_extract_yaml():
    """Unit test for commits.extract_yaml()."""
    yml = changer_lib.commits.extract_yaml(TEST_MESSAGE)
    assert yml == {"breaking": False, "type": "feature", "issue": 3}


def test_extract_commit():
    """Unit test for commits.extract_commit()."""
    commit = changer_lib.commits.extract_commit(TEST_MESSAGE)
    assert commit.subject == "This is a sample commit"
    assert not commit.is_breaking_change
    assert commit.issue == "3"
    assert commit.type == "feature"
