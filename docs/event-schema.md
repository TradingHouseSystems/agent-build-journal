# Unified Event Schema

Every transcript format is normalized into the same event stream before
attribution or decision extraction runs.

## Session

| Field | Type | Notes |
| --- | --- | --- |
| session_id | string | Stable hash of harness + start time + repo path |
| harness | string | Source coding harness identifier |
| repo_path | string | Absolute path of the working repository |
| started_at | timestamp | Session start, UTC |
| ended_at | timestamp | Session end, UTC, nullable while live |
| source_file | string | Original transcript path |

## Event

| Field | Type | Notes |
| --- | --- | --- |
| event_id | string | session_id + sequence number |
| session_id | string | Parent session |
| seq | integer | Order within the session |
| ts | timestamp | Event time, UTC |
| kind | enum | user_turn, assistant_turn, tool_call, file_edit, command |
| text | string | Raw text, preserved verbatim for citations |
| source_line | integer | Line number in the original transcript |
| paths | string[] | File paths touched, for file_edit events |
| tool | string | Tool name, for tool_call events, nullable |

Citations always resolve to `source_file` + `source_line`. Extracted
decisions must carry at least one citation or fail validation.

## Attribution

| Field | Type | Notes |
| --- | --- | --- |
| commit_sha | string | Git commit |
| hunk_id | string | commit_sha + file path + hunk index |
| session_id | string | Attributed session, nullable for manual edits |
| confidence | float | 0.0 to 1.0, calibrated |
| signals | object | timestamp window, path overlap, hunk similarity |
