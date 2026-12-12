# Fixtures

Sample inputs for parser and attribution tests.

- `sample-session.jsonl` - one short normalized session, including a
  file_edit event used by the attribution fixtures.

Planned fixtures: overlapping sessions editing the same file, a manual human
commit between agent sessions, an amended commit, and malformed transcript
lines that must be skipped without failing the ingest.
