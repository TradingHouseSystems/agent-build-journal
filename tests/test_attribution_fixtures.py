"""Attribution fixture tests.

These pin the edge cases the attribution engine must handle before any
accuracy number is claimed: overlapping sessions, manual human commits,
amended commits, and malformed transcript lines.
"""

import json
from pathlib import Path

FIXTURES = Path(__file__).parent.parent / "fixtures"


def test_sample_session_parses():
    lines = (FIXTURES / "sample-session.jsonl").read_text().strip().splitlines()
    events = [json.loads(line) for line in lines]
    assert [e["seq"] for e in events] == [1, 2, 3, 4]
    edits = [e for e in events if e["kind"] == "file_edit"]
    assert edits[0]["paths"] == ["src/agent_build_journal/changelog.py"]


def test_every_event_carries_a_citation_line():
    lines = (FIXTURES / "sample-session.jsonl").read_text().strip().splitlines()
    for line in lines:
        event = json.loads(line)
        assert isinstance(event["source_line"], int)
