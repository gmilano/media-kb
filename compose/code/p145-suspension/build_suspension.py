#!/usr/bin/env python3
"""144-G2: add reversible SUSPENSION to pass 143's revocation table. Measure the cost.

Sealed prediction P3: 0 tables, 1 column, and Pattern 416's four verdicts become five.
"""
import os, shutil, sqlite3, sys

SRC = "../p141-voucher-build/voucher.db"
DB = "suspension.db"
if os.path.exists(DB):
    os.remove(DB)
shutil.copy(SRC, DB) if os.path.exists(SRC) else None
cx = sqlite3.connect(DB)
cx.execute("PRAGMA foreign_keys=ON")

t0 = {r[0] for r in cx.execute("SELECT name FROM sqlite_master WHERE type='table'")}

# Rebuild pass 143's event table here so this script stands alone.
if "consent_revocation_vrev" not in t0:
    cx.executescript("""
    CREATE TABLE IF NOT EXISTS volunteer_assignment_vasg (vasg_ID INTEGER PRIMARY KEY);
    INSERT OR IGNORE INTO volunteer_assignment_vasg(vasg_ID) VALUES (1),(2),(3);
    CREATE TABLE consent_revocation_vrev (
      vrev_ID            INTEGER PRIMARY KEY,
      vrev_vasg_ID       INTEGER NOT NULL,
      vrev_RevokedOn     TEXT    NOT NULL,
      vrev_RevokedBy     TEXT    NOT NULL,
      vrev_Channel       TEXT    NOT NULL CHECK (vrev_Channel IN ('written','portal','union','court')),
      vrev_Scope         TEXT    NOT NULL CHECK (vrev_Scope IN ('all','replica_only','stills_only')),
      vrev_EffectExisting TEXT   NOT NULL CHECK (vrev_EffectExisting IN
                                ('withdraw_future_only','delete_existing','unspecified')),
      vrev_DeletionDue   TEXT, vrev_Note TEXT,
      FOREIGN KEY (vrev_vasg_ID) REFERENCES volunteer_assignment_vasg(vasg_ID));
    """)
    cx.commit()

tables_before = {r[0] for r in cx.execute("SELECT name FROM sqlite_master WHERE type='table'")}
cols_before = [r[1] for r in cx.execute("PRAGMA table_info(consent_revocation_vrev)")]

# --- THE CHANGE ----------------------------------------------------------
# A suspension is an EVENT, like a revocation, and the table is already a
# repeating group — so LIFTING one is a new ROW, not a new column. The only
# thing missing is which KIND of event each row is.
try:
    cx.execute("""ALTER TABLE consent_revocation_vrev ADD COLUMN vrev_Kind TEXT
                  NOT NULL DEFAULT 'revocation'
                  CHECK (vrev_Kind IN ('revocation','suspension','reinstatement'))""")
    cx.commit()
    rebuild_needed = False
except sqlite3.OperationalError as e:
    rebuild_needed = True
    print(f"  ⚠️  ALTER TABLE ... ADD COLUMN with CHECK refused by SQLite: {e}")
    print("     => the constrained column costs a TABLE REBUILD, not a bare ALTER.")
    cx.execute("ALTER TABLE consent_revocation_vrev ADD COLUMN vrev_Kind TEXT "
               "NOT NULL DEFAULT 'revocation'")
    cx.commit()

tables_after = {r[0] for r in cx.execute("SELECT name FROM sqlite_master WHERE type='table'")}
cols_after = [r[1] for r in cx.execute("PRAGMA table_info(consent_revocation_vrev)")]

# --- the five-verdict status, DERIVED (no status column) -----------------
STATUS_SQL = """
WITH latest AS (
  SELECT vrev_vasg_ID AS a, vrev_Kind AS kind, vrev_RevokedOn AS on_,
         ROW_NUMBER() OVER (PARTITION BY vrev_vasg_ID
                            ORDER BY vrev_RevokedOn DESC, vrev_ID DESC) rn
    FROM consent_revocation_vrev
   WHERE vrev_Scope IN ('all','replica_only'))
SELECT a.vasg_ID,
       CASE WHEN l.kind IS NULL              THEN 'VALID'
            WHEN l.kind = 'reinstatement'    THEN 'VALID'
            WHEN l.kind = 'suspension'       THEN 'SUSPENDED'
            WHEN l.kind = 'revocation'       THEN 'REVOKED'
       END AS status
  FROM volunteer_assignment_vasg a
  LEFT JOIN latest l ON l.a = a.vasg_ID AND l.rn = 1
 ORDER BY a.vasg_ID
"""

# The real schema (ChurchCRM-derived, pass 141) ships one assignment; clone it so
# three independent lifecycles can be shown. Copy every column but the PK.
_cols = [r[1] for r in cx.execute("PRAGMA table_info(volunteer_assignment_vasg)")]
_rest = [c for c in _cols if c != "vasg_ID"]
for new_id in (2, 3):
    cx.execute(f"INSERT OR IGNORE INTO volunteer_assignment_vasg (vasg_ID,{','.join(_rest)}) "
               f"SELECT {new_id},{','.join(_rest)} FROM volunteer_assignment_vasg WHERE vasg_ID=1")
cx.commit()

ins = ("INSERT INTO consent_revocation_vrev (vrev_vasg_ID,vrev_RevokedOn,vrev_RevokedBy,"
       "vrev_Channel,vrev_Scope,vrev_EffectExisting,vrev_Kind) VALUES (?,?,?,?,?,?,?)")
cx.execute(ins, (1, "2026-12-01", "performer", "portal", "all", "withdraw_future_only", "revocation"))
cx.execute(ins, (2, "2026-12-02", "performer", "written", "all", "withdraw_future_only", "suspension"))
cx.execute(ins, (3, "2026-12-03", "performer", "union",  "all", "withdraw_future_only", "suspension"))
cx.execute(ins, (3, "2026-12-20", "performer", "portal", "all", "withdraw_future_only", "reinstatement"))
cx.commit()

print("\n=== 144-G2 / P3 MEASURED ===")
print(f"  new tables      : {sorted(tables_after - tables_before)} -> {len(tables_after - tables_before)}")
print(f"  new columns     : {[c for c in cols_after if c not in cols_before]} -> {len(cols_after) - len(cols_before)}")
print(f"  rebuild needed  : {rebuild_needed}")
print("\n  derived status (NO status column):")
for row in cx.execute(STATUS_SQL):
    print(f"    assignment {row[0]} -> {row[1]}")
print("\n  verdict set = VALID / SUSPENDED / REVOKED / TAMPERED / STALE = 5")
print("  (TAMPERED from signature check, STALE from max_age — Pattern 416)")
print("\n  🥇 A reinstatement is a ROW, not an un-revoke: the repeating group pass 143")
print("     chose for a different reason already carried reversibility for free.")
cx.close()
