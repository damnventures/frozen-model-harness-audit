"""Regenerate register/prereg-log.md from the released register and a section-stamped book.

The original book is not released. Supply it explicitly with --book. Use --output
to check a rendering without replacing the archived log.
"""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def sections(row):
    text = " ".join(str(row.get(key, "")) for key in ("where", "status", "read", "number"))
    found = re.findall(r"§(\d+[a-z]?)", text)
    return list(dict.fromkeys(found))


def section_key(section):
    match = re.match(r"(\d+)([a-z]?)", section)
    return int(match.group(1)), match.group(2)


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", type=Path, required=True, help="section-stamped runner book")
    parser.add_argument("--register", type=Path, default=ROOT / "register" / "bets.json")
    parser.add_argument("--output", type=Path, default=ROOT / "register" / "prereg-log.md")
    parser.add_argument("--rows", type=int, default=150)
    args = parser.parse_args()

    stamps = {}
    for match in re.finditer(r"^#{2,4} §(\d+[a-z]?)[^\n]*?\((\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2}Z)?)", args.book.read_text(encoding="utf-8"), re.M):
        stamps.setdefault(match.group(1), match.group(2))

    all_rows = json.loads(args.register.read_text(encoding="utf-8"))["bets"]
    rows = all_rows[: args.rows]
    row_sections = [sorted(sections(row), key=section_key) for row in rows]
    dated_earliest = sum(bool(cited and stamps.get(cited[0])) for cited in row_sections)
    dated_latest = sum(bool(cited and stamps.get(cited[-1])) for cited in row_sections)
    later = len(all_rows) - len(rows)
    register_path = args.register.relative_to(ROOT).as_posix() if args.register.is_relative_to(ROOT) else str(args.register)
    lines = [
        "# Appendix: archive section-date index (register row → cited book sections and their stamps)",
        "",
        f"Regenerated from `{register_path}` ({len(rows)} rows) by `instruments/prereg_log.py`. 'filed' is the stamp of the earliest cited section, 'read' of the latest; rows citing one section were filed and read in it; rows citing none were registered before the book's section stamps began (September) and carry the register's own status text. These are dates as written in the archive, not independent launch or pre-outcome registration records. The table has {dated_earliest} dated earliest and {dated_latest} dated latest entries. Register rows {len(rows) + 1}–{len(all_rows)} are outside this table; all {later} carry dated status markers. Rows 150, 151 and 156 contain chronology conflicts or unresolved clock order, and retrospective analyses remain retrospective. See `bets.json` → `evidence_corrections.chronology_eligibility_and_difficulty`.",
        "",
        "| # | row | status | bar / read (as registered) | sections | filed | read |",
        "|---|---|---|---|---|---|---|",
    ]
    for index, (row, cited) in enumerate(zip(rows, row_sections), 1):
        filed = stamps.get(cited[0], "") if cited else ""
        read = stamps.get(cited[-1], "") if cited else ""
        lines.append(f"| {index} | `{cell(row['id'])}` | {cell(row.get('status', ''))[:60]} | {cell(row.get('number', ''))[:160]} | {' '.join('§' + section for section in cited)} | {filed} | {read} |")
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"prereg log: {len(rows)} rows; {sum(bool(cited) for cited in row_sections)} with sections; {len(stamps)} section stamps; output {args.output}")


if __name__ == "__main__":
    main()
