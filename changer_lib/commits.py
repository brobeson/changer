"""Implementation of changer functionality."""

import dataclasses
import yaml


@dataclasses.dataclass
class Commit:
    """
    Encapsulate the metadata for a single Git commit.

    Attributes:
        subject(str): The subject line of the commit.
        type(str): The type of change for the commit: feature, bug fix, test, etc.
        issue(str): An optional ID connecting the commit to an issue in an issue tracking database.
        is_breaking_change(bool): ``True`` indicates that this commit is a breaking change.
            ``False`` indicates this commit is not a breaking change.
    """

    subject: str
    type: str
    issue: str = ""
    is_breaking_change: bool = False


def extract_commit(commit_message: str) -> Commit:
    """
    Extract complete changer metadata from a Git commit message.

    Args:
        commit_message (str): Extract metadata from this commit message.

    Returns:
        Commit: Metadata required by changer from ``commit_message``.
    """
    yml = extract_yaml(commit_message)
    subject = commit_message.splitlines()[0]
    return Commit(subject, yml["type"], str(yml["issue"]), yml["breaking"])


def extract_yaml(commit_message: str) -> dict:
    """
    Extract the YAML document from a commit message.

    Args:
        commit_message (str): The full Git commit message.

    Returns:
        dict: The YAML document embedded in ``commit_message``. If there is no YAML in
            ``commit_message``, return an empty dictionary.
    """
    message_lines = commit_message.splitlines()
    try:
        i = message_lines.index("---")
        j = message_lines.index("...")
        return yaml.safe_load("\n".join(message_lines[i : j + 1]))["changer"]

    except ValueError:
        return {}
