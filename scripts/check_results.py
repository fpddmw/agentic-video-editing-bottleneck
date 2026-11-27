"""Recount the published experiment tables from the recorded observations."""

from collections import defaultdict
import json
from pathlib import Path


DATA = Path(__file__).resolve().parent.parent / "data"


def read(name):
    return json.loads((DATA / name).read_text())


def main():
    summary = read("summary.json")
    observations = defaultdict(list)
    for line in (DATA / "perception.jsonl").read_text().splitlines():
        row = json.loads(line)
        observations[row["arm"]].append(row)
    for arm, expected, *_ in summary["perception"]["breakdown"]:
        rows = observations[arm]
        assert len({row["event"] for row in rows}) == len(rows)
        value = f"{sum(row['correct'] for row in rows)}/{len(rows)}"
        assert value == expected, (arm, value, expected)
        print(f"{arm}: {value}")
    assert sum(map(len, observations.values())) == summary["perception"]["scored_observations"]

    queries = {row["id"] for row in read("queries.json")}
    for method, counts in summary["retrieval"].items():
        result = read(f"retrieval-{method}.json")
        assert {row["id"] for row in result["queries"]} == queries
        eligible = [row for row in result["queries"] if row["answer_exists"]]
        for cutoff in (1, 5, 10):
            hits = sum(
                any(candidate["match_grade"] == 3 for candidate in row["rankings"][:cutoff])
                for row in eligible
            )
            assert hits == counts["all"][f"hit@{cutoff}"], (method, cutoff, hits)
            print(f"{method} Hit@{cutoff}: {hits}/{len(eligible)}")
        print(f"{method} no-answer queries: {len(queries) - len(eligible)}")

    for task, attempt in sorted(summary["formal_attempts"].items()):
        print(f"{task}: {attempt['status']}")
        if attempt["status"] == "rendered":
            assert read(f"{task}-qc.json")["decodes"]


if __name__ == "__main__":
    main()
