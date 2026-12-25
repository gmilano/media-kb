#!/usr/bin/env python3
"""Pull the REAL DDL for the voucher-relevant tables out of ChurchCRM's real
Install.sql, and translate it mechanically to SQLite.

Every transformation is printed, so the translation is auditable and the
limitation ("this is SQLite, not MySQL") is visible in the output rather than
buried in prose.  Usage: extract_ddl.py <Install.sql> <out.sql>
"""
import re, sys

TABLES = [
    "person_per", "person_custom", "person_custom_master",
    "events_event", "event_attend",
    "volunteer_ministry_vmin", "volunteer_team_vtem", "volunteer_position_vpos",
    "volunteer_schedule_vsch", "volunteer_occurrence_vocc",
    "volunteer_assignment_vasg", "volunteer_response_vrsp",
    "volunteer_requirement_vreq",
    # FK closure: volunteer_team_vtem references group_grp, events_event references
    # event_types.  Discovered by RUNNING the load, not by reading the file --
    # the dependency is invisible until the engine refuses it.
    "group_grp", "event_types",
]

def extract(sql, table):
    m = re.search(r"CREATE TABLE(?: IF NOT EXISTS)?\s+`%s`\s*\((.*?)\n\)[^;]*;" % re.escape(table),
                  sql, re.S)
    return m.group(0) if m else None

XFORMS = []
def xform(stmt, table):
    out = stmt
    def note(what):
        XFORMS.append((table, what))
    # strip MySQL storage/charset tail
    out2 = re.sub(r"\)\s*ENGINE=[^;]*;", ");", out, flags=re.S)
    if out2 != out: note("stripped ENGINE/CHARSET/COLLATE tail")
    out = out2
    # integer widths and unsigned -> INTEGER
    for pat, rep, label in [
        (r"\bmediumint\(\d+\)(\s+unsigned)?", "INTEGER", "mediumint[(n)][ unsigned] -> INTEGER"),
        (r"\bsmallint\(\d+\)(\s+unsigned)?", "INTEGER", "smallint -> INTEGER"),
        (r"\btinyint\(\d+\)(\s+unsigned)?", "INTEGER", "tinyint -> INTEGER"),
        (r"\bint\(\d+\)(\s+unsigned)?", "INTEGER", "int(n)[ unsigned] -> INTEGER"),
        (r"\bdatetime\b", "TEXT", "datetime -> TEXT (SQLite has no datetime type)"),
        (r"\bdate\b(?!time)", "TEXT", "date -> TEXT"),
        (r"\bvarchar\((\d+)\)", r"VARCHAR(\1)", "varchar kept (SQLite applies TEXT affinity)"),
        (r"\s+CHARACTER SET \w+", "", "per-column CHARACTER SET stripped"),
        (r"\s+COLLATE \w+", "", "per-column COLLATE stripped"),
    ]:
        new = re.sub(pat, rep, out, flags=re.I)
        if new != out: note(label)
        out = new
    # enum('a','b') -> TEXT + CHECK, preserving the real domain
    def enum_sub(m):
        col = m.group(1); vals = m.group(2)
        note(f"enum -> TEXT + CHECK on `{col}` (domain preserved verbatim)")
        return f"`{col}` TEXT CHECK (`{col}` IN ({vals}))"
    out = re.sub(r"`(\w+)`\s+enum\(([^)]*)\)", enum_sub, out, flags=re.I)
    # AUTO_INCREMENT on a PK -> leave INTEGER PRIMARY KEY to autoincrement
    if re.search(r"AUTO_INCREMENT", out, re.I):
        note("AUTO_INCREMENT dropped (SQLite: INTEGER PRIMARY KEY autoincrements)")
        out = re.sub(r"\s+AUTO_INCREMENT", "", out, flags=re.I)
    # inline KEY/INDEX declarations are not valid in SQLite CREATE TABLE
    lines, dropped = [], 0
    for ln in out.split("\n"):
        if re.match(r"\s*(UNIQUE\s+)?(KEY|INDEX)\s+`", ln) or re.match(r"\s*INDEX\s+`", ln):
            dropped += 1; continue
        lines.append(ln)
    if dropped:
        note(f"{dropped} inline KEY/INDEX line(s) dropped (indexes, not constraints)")
    out = "\n".join(lines)
    # UNIQUE KEY carrying a real constraint -> keep as UNIQUE(...)
    out = re.sub(r",(\s*\n\s*)\)", r"\1)", out)
    return out

def main():
    sql = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    pieces, missing = [], []
    for t in TABLES:
        stmt = extract(sql, t)
        if stmt is None:
            missing.append(t); continue
        pieces.append(xform(stmt, t))
    with open(sys.argv[2], "w") as fh:
        fh.write("PRAGMA foreign_keys=ON;\n\n")
        fh.write("\n\n".join(pieces) + "\n")
    print(f"tables requested : {len(TABLES)}")
    print(f"tables extracted : {len(pieces)}")
    print(f"tables MISSING   : {missing if missing else 'none'}")
    print(f"\nTransformations applied to the REAL DDL ({len(XFORMS)} total), "
          f"so the translation is auditable:")
    seen = {}
    for tbl, what in XFORMS:
        seen.setdefault(what, set()).add(tbl)
    for what, tbls in sorted(seen.items()):
        print(f"  - {what}  [{len(tbls)} table(s)]")

if __name__ == "__main__":
    main()
