"""Offline application routing demo; no hiring decisions."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROLES = {"Frontend Developer": ["frontend developer", "front-end developer"],
         "Web Administrator": ["web administrator", "web admin"],
         "HR Operations": ["hr operations", "hr generalist"]}

def route(subject):
    matches = [role for role, aliases in ROLES.items()
               if any(re.search(r"\b" + re.escape(alias) + r"\b", subject.casefold())
                      for alias in aliases)]
    return matches[0] if len(matches) == 1 else "Manual routing"

def main():
    with (ROOT / "sample_applications.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    with (ROOT / "review_queue.csv").open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=["application_id", "suggested_role", "status"])
        writer.writeheader()
        for row in rows:
            writer.writerow({"application_id": row["application_id"],
                             "suggested_role": route(row["subject"]),
                             "status": "Pending human review"})
    print(f"Prepared {len(rows)} records for review.")

if __name__ == "__main__":
    main()
