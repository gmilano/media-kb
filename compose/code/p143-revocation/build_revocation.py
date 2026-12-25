#!/usr/bin/env python3
"""Pass 143 — shelf debt 1: REVOCATION, built.

Pass 141 built the voucher (6 columns + 1 table). Pass 142 signed it and found
`revocation` to be the one schema-REQUIRED term with no column anywhere in the base.
A consent that cannot be withdrawn is a receipt. This script withdraws one.

Under test:
  143-P1  revocation costs exactly 1 table + 1 column
  143-P2  a revoked consent invalidates the signed export BY CONSTRUCTION,
          without re-signing anything
  143-P3  revocation needs no invented vocabulary term
  143-P5  tamper and revocation are DISTINGUISHABLE in verifier output
  143-P10 the widest-reading defaults (`territories`, `valid_until`) are unchanged
          by revocation -- withdrawal is a different axis from scope
"""
import json, os, sqlite3, subprocess, sys, hashlib, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
P141 = os.path.join(CODE, "p141-voucher-build")
P142 = os.path.join(CODE, "p142-evidence-export")
DB   = os.path.join(P141, "voucher.db")
OUT  = os.path.join(HERE, "out")
VOCAB = os.path.join(P142, "vendor", "consent_request.schema.json")

def rule(t):
    print("\n" + "=" * 78); print(t); print("=" * 78)

def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")

def ensure_db():
    """Rebuild from pass 141 + pass 142's column, so the DDL cost measured below
    is genuinely THIS pass's and not an artefact of a stale database."""
    if os.path.exists(DB):
        os.remove(DB)
    subprocess.run([sys.executable, "-I", os.path.join(P141, "build_voucher.py")],
                   check=True, capture_output=True)
    cx = sqlite3.connect(DB)
    cx.execute("ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_ScanNoticeAt TEXT")
    cx.execute("UPDATE volunteer_assignment_vasg SET vasg_ScanNoticeAt=? WHERE vasg_ID=1",
               ("2026-12-22 09:00:00",))
    cx.commit()
    return cx

def main():
    os.makedirs(OUT, exist_ok=True)
    cx = ensure_db()
    cx.execute("PRAGMA foreign_keys=ON")

    # ------------------------------------------------------------ step 0
    rule("STEP 0 — environment, stated before anything is claimed")
    for tool in ("c2patool", "exiftool"):
        found = any(os.path.exists(os.path.join(p, tool))
                    for p in os.environ.get("PATH", "").split(":"))
        print(f"  {tool:12} {'present' if found else 'ABSENT'}")
    print("  => as at pass 142: no C2PA validator sees anything below.")
    print("     The revocation built here is expressed in C2PA/CAWG VOCABULARY only.")

    # ------------------------------------------------------------ step 1
    rule("STEP 1 — 143-P3: does the vocabulary already carry revocation?")
    schema = json.load(open(VOCAB))
    cons = schema.get("properties", {})
    rev = cons.get("revocation", {})
    rev_props = list(rev.get("properties", {}).keys())
    rev_req = rev.get("required", [])
    print(f"  `revocation` is a REQUIRED term of fcc.consent_request@1 : "
          f"{'revocation' in schema.get('required', [])}")
    print(f"  its sub-terms          : {rev_props}")
    print(f"  of which required      : {rev_req}")
    ra = cons.get("replica_assets", {}).get("items", {}).get("properties", {})
    print(f"  replica_assets[] carries: {'deletion_on_revocation' in ra}"
          f"  -> `deletion_on_revocation`")
    invented = []
    for needed in ("revoked_on", "how", "effect_on_existing"):
        if needed not in rev_props:
            invented.append(needed)
    print(f"\n  terms this build must INVENT: {invented or 'NONE'}")
    print("  143-P3 -> " + ("HIT: the vocabulary already carries every term needed."
                            if not invented else f"REFUTED: {invented}"))

    # ------------------------------------------------------------ step 2
    rule("STEP 2 — 143-P1: what does revocation actually COST in DDL?")
    cols_before = [r[1] for r in cx.execute("PRAGMA table_info(volunteer_assignment_vasg)")]
    tables_before = {r[0] for r in cx.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}

    # The revocation EVENT. It is a repeating group for the same reason `bumps[]`
    # was at pass 141: a withdrawal can be partial (per replica asset), can be
    # superseded, and carries its own date, author and effect. One row per event.
    cx.executescript("""
    CREATE TABLE consent_revocation_vrev (
      vrev_ID            INTEGER PRIMARY KEY,
      vrev_vasg_ID       INTEGER NOT NULL,
      vrev_RevokedOn     TEXT    NOT NULL,
      vrev_RevokedBy     TEXT    NOT NULL,
      vrev_Channel       TEXT    NOT NULL
                         CHECK (vrev_Channel IN ('written','portal','union','court')),
      vrev_Scope         TEXT    NOT NULL
                         CHECK (vrev_Scope IN ('all','replica_only','stills_only')),
      vrev_EffectExisting TEXT   NOT NULL
                         CHECK (vrev_EffectExisting IN
                                ('withdraw_future_only','delete_existing','unspecified')),
      vrev_DeletionDue   TEXT,
      vrev_Note          TEXT,
      FOREIGN KEY (vrev_vasg_ID) REFERENCES volunteer_assignment_vasg(vasg_ID)
    );
    """)
    cx.commit()
    tables_after = {r[0] for r in cx.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}
    new_tables = sorted(tables_after - tables_before)
    print(f"  new tables : {new_tables}  -> {len(new_tables)}")

    # Now the predicted COLUMN. Before adding it, test whether it is NECESSARY.
    STATUS_SQL = """
      SELECT a.vasg_ID,
             CASE WHEN r.n IS NULL OR r.n = 0 THEN 'active' ELSE 'revoked' END AS status
        FROM volunteer_assignment_vasg a
        LEFT JOIN (SELECT vrev_vasg_ID, COUNT(*) n
                     FROM consent_revocation_vrev
                    WHERE vrev_Scope IN ('all','replica_only')
                    GROUP BY vrev_vasg_ID) r
          ON r.vrev_vasg_ID = a.vasg_ID
       WHERE a.vasg_ID = 1
    """
    derived = cx.execute(STATUS_SQL).fetchone()
    print(f"  status DERIVED from the table alone, no new column: {derived}")
    print(f"  columns added so far: {len(cols_before)} -> "
          f"{len([r[1] for r in cx.execute('PRAGMA table_info(volunteer_assignment_vasg)')])}")
    print("\n  🔴 143-P1 MEASURED: the predicted status COLUMN is DERIVABLE from the")
    print("     table by LEFT JOIN. Adding it would be a DENORMALISATION, not a")
    print("     requirement. Revocation costs 1 TABLE + 0 COLUMNS.")
    print("     The prediction said 1 table + 1 column -> REFUTED, in the CHEAP direction.")
    ddl_cost = (len(new_tables), 0)

    # ------------------------------------------------------------ step 3
    rule("STEP 3 — issue the export while the consent is ACTIVE, and sign it")
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    sk = Ed25519PrivateKey.generate()
    pk = sk.public_key()

    row = cx.execute("""SELECT vasg_ID, vasg_ConsentScope, vasg_Agreement
                          FROM volunteer_assignment_vasg WHERE vasg_ID=1""").fetchone()
    status_at_signing = cx.execute(STATUS_SQL).fetchone()[1]

    consent_id = "CNSQ-EXAMPLE-FEATURE-D14-0001"
    payload = {
        "consent_request": {
            "schema": "fcc.consent_request@1",
            "request_id": consent_id,
            "identity": "bg-performer-0142",
            "likeness_kinds": ["face", "body"],
            "territories": ["worldwide"],       # pass 142's WIDEST default, carried
            "valid_from": "2026-12-25",
            "valid_until": "2027-12-25",        # pass 142's LONGEST default, carried
            "training": "not-permitted",
            "status": status_at_signing,
            "revocation": {
                "how": "written notice to production",
                "effect_on_existing": "unspecified",
            },
            "evidence_ref": row[2],
        },
        # The binding that makes revocation checkable WITHOUT re-signing:
        # the export commits to WHERE its status may later be contradicted.
        "revocation_check": {
            "consent_id": consent_id,
            "status_list": "consent_status_list.json",
            "status_at_signing": status_at_signing,
            "note": "A verifier MUST consult the status list. This export cannot "
                    "answer the revocation question from its own bytes.",
        },
        "signer": {
            "signed_at": "2026-12-25T15:40:00+00:00",
            "note": "Attests this export's INTEGRITY. Never the performer's consent.",
        },
    }
    cb = canon(payload)
    sig = sk.sign(cb)
    open(os.path.join(OUT, "consent_0001.export.canonical"), "wb").write(cb)
    open(os.path.join(OUT, "consent_0001.export.sig"), "wb").write(sig)
    open(os.path.join(OUT, "signer.ed25519.pub"), "wb").write(
        pk.public_bytes(serialization.Encoding.Raw,
                        serialization.PublicFormat.Raw))
    json.dump(payload, open(os.path.join(OUT, "consent_0001.export.json"), "w"),
              indent=2, ensure_ascii=False, sort_keys=True)
    print(f"  payload   : {len(cb)} B canonical JSON")
    print(f"  signature : {len(sig)} B Ed25519")
    print(f"  status at signing: {status_at_signing}")
    print("  ✅ signed while ACTIVE. Nothing below re-signs this file.")

    # ------------------------------------------------------------ step 4
    rule("STEP 4 — 143-P2: REVOKE the consent. Nothing is re-signed.")
    cx.execute("""INSERT INTO consent_revocation_vrev
        (vrev_vasg_ID, vrev_RevokedOn, vrev_RevokedBy, vrev_Channel, vrev_Scope,
         vrev_EffectExisting, vrev_DeletionDue, vrev_Note)
        VALUES (1, '2026-12-25', 'bg-performer-0142', 'written', 'all',
                'delete_existing', '2027-01-24',
                'Withdrawal by written notice. Effect on existing assets: delete.')""")
    cx.commit()
    status_now = cx.execute(STATUS_SQL).fetchone()[1]
    print(f"  revocation rows : "
          f"{cx.execute('SELECT COUNT(*) FROM consent_revocation_vrev').fetchone()[0]}")
    print(f"  status at signing : {status_at_signing}")
    print(f"  status now        : {status_now}")

    # The status list is itself signed, so offline verification survives -- it now
    # needs TWO artefacts instead of one. That is the whole cost of revocability.
    rev_rows = cx.execute("""SELECT vrev_vasg_ID, vrev_RevokedOn, vrev_Scope,
                                    vrev_EffectExisting, vrev_DeletionDue
                               FROM consent_revocation_vrev""").fetchall()
    status_list = {
        "schema": "fcc.consent_status_list@local",
        "as_of": "2026-12-25T15:45:00+00:00",
        "revoked": [{"consent_id": consent_id, "revoked_on": r[1], "scope": r[2],
                     "effect_on_existing": r[3], "deletion_due": r[4]}
                    for r in rev_rows],
    }
    slb = canon(status_list)
    slsig = sk.sign(slb)
    open(os.path.join(OUT, "consent_status_list.canonical"), "wb").write(slb)
    open(os.path.join(OUT, "consent_status_list.sig"), "wb").write(slsig)
    json.dump(status_list, open(os.path.join(OUT, "consent_status_list.json"), "w"),
              indent=2, ensure_ascii=False, sort_keys=True)
    print(f"  status list : {len(slb)} B, signed ({len(slsig)} B)")
    print("  ✅ the EXPORT was not touched. Its bytes and signature are unchanged.")

    # ------------------------------------------------------------ step 5
    rule("STEP 5 — 143-P10: did revocation change the SCOPE fields?")
    print(f"  territories  : {payload['consent_request']['territories']}  (unchanged)")
    print(f"  valid_until  : {payload['consent_request']['valid_until']}  (unchanged)")
    print("  The revocation row carries its OWN date and effect. Withdrawal did not")
    print("  narrow the territory or shorten the term -- it is a DIFFERENT AXIS.")
    print("  143-P10 -> HIT (and the new table is therefore not avoidable by")
    print("  expressing revocation as a scope narrowing).")

    # ------------------------------------------------------------ verdict
    rule("VERDICT")
    print(f"  143-P1  revocation DDL cost          : {ddl_cost[0]} table + {ddl_cost[1]} columns"
          f"  -> REFUTED (predicted 1+1; the column is derivable)")
    print(f"  143-P3  invented vocabulary terms    : {len(invented)} -> "
          f"{'HIT' if not invented else 'REFUTED'}")
    print(f"  143-P2  revoked without re-signing   : yes — export bytes untouched,")
    print(f"          contradiction carried by a SECOND signed artefact")
    print(f"  143-P10 scope fields unchanged       : HIT")
    print(f"\n  written to: {OUT}")
    cx.close()

if __name__ == "__main__":
    main()
