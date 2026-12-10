#!/usr/bin/env python3
"""Starter learning template: summarise an employee IT offboarding
checklist CSV.

Usage:
    python3 scripts/offboarding-summary.py employee-it-offboarding-checklist.csv
    python3 scripts/offboarding-summary.py employee-it-offboarding-checklist.csv --as-of 2026-12-10

Reads a CSV with columns: leaver_id, leaver_role, category, task,
owner, due_date, completed_date, status, priority, note. Category
must be one of: Accounts, Devices, Access, Handover. Status must be
one of: Pending, Done. Priority must be one of: High, Medium, Low.
Prints the total tasks, the counts by category, status and priority,
the tasks overdue as of the reference date, the tasks due within
seven days, and a per-leaver completion summary. Sample data only;
it is not a production tool. Always verify the checklist against
the real offboarding before trusting it.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_CATEGORIES = ("Accounts", "Devices", "Access", "Handover")
VALID_STATUSES = ("Pending", "Done")
VALID_PRIORITIES = ("High", "Medium", "Low")


def parse_date(text, line_no):
    if not text.strip():
        return None
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        print(f"Line {line_no}: bad date {text!r} (expected YYYY-MM-DD)",
              file=sys.stderr)
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the offboarding CSV")
    parser.add_argument("--as-of", default=None,
                        help="Reference date YYYY-MM-DD (default: today)")
    args = parser.parse_args()

    if args.as_of:
        try:
            today = datetime.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"Bad --as-of date {args.as_of!r} (expected YYYY-MM-DD)",
                  file=sys.stderr)
            return 2
    else:
        today = datetime.date.today()

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"leaver_id", "leaver_role", "category", "task",
                    "owner", "due_date", "completed_date", "status",
                    "priority", "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["category"] not in VALID_CATEGORIES:
                errors.append(f"Line {line_no}: bad category "
                              f"{row['category']!r}")
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            if row["priority"] not in VALID_PRIORITIES:
                errors.append(f"Line {line_no}: bad priority "
                              f"{row['priority']!r}")
            row["_due"] = parse_date(row["due_date"], line_no)
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(rows)
    done = [r for r in rows if r["status"] == "Done"]
    pending = [r for r in rows if r["status"] == "Pending"]
    by_category = defaultdict(int)
    by_priority = defaultdict(int)
    for row in pending:
        by_category[row["category"]] += 1
        by_priority[row["priority"]] += 1

    overdue = [r for r in pending
               if r["_due"] and r["_due"] < today]
    soon = [r for r in pending
            if r["_due"] and today <= r["_due"]
            <= today + datetime.timedelta(days=7)]

    per_leaver = defaultdict(lambda: [0, 0])
    for row in rows:
        per_leaver[row["leaver_id"]][0] += 1
        if row["status"] == "Done":
            per_leaver[row["leaver_id"]][1] += 1

    print(f"Employee IT offboarding summary (as of {today})")
    print(f"Total tasks: {total} ({len(done)} done, {len(pending)} pending)")
    print("Pending by category:")
    for category in VALID_CATEGORIES:
        print(f"  {category}: {by_category[category]}")
    print("Pending by priority:")
    for priority in VALID_PRIORITIES:
        print(f"  {priority}: {by_priority[priority]}")
    print(f"Overdue: {len(overdue)}")
    for r in overdue:
        print(f"  {r['leaver_id']} — {r['task']} (due {r['due_date']}, "
              f"owner {r['owner']}, {r['priority']} priority)")
    print(f"Due within 7 days: {len(soon)}")
    for r in soon:
        print(f"  {r['leaver_id']} — {r['task']} (due {r['due_date']}, "
              f"owner {r['owner']}, {r['priority']} priority)")
    print("Completion by leaver:")
    for leaver in sorted(per_leaver):
        count, finished = per_leaver[leaver]
        print(f"  {leaver}: {finished}/{count} done")
    fully_done = [l for l, (c, f) in per_leaver.items() if c == f]
    print(f"Leavers fully offboarded: {len(fully_done)} of "
          f"{len(per_leaver)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
