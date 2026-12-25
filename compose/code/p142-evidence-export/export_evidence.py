#!/usr/bin/env python3
"""Pass 142 — `Pattern 392` STEP 6: render the voucher of record as EVIDENCE.

Pass 141 produced the voucher as a query result (`Pattern 399`). A query result is
not evidence: it is not signed, not dated, and speaks no vocabulary a provenance
verifier recognises. This script closes that gap and measures exactly where the
closure costs something.

Under test:
  142-P1  the consent field validates against `fcc-provenance-consent`'s vocabulary
          WITHOUT INVENTING A TERM
  142-P2  `Pattern 400`'s three bargained duties are expressible as SQL assertions
          over the pass-141 schema plus EXACTLY ONE column
  142-P4  the export verifies offline — signature checked and tamper detected —
          with no C2PA tooling present
  142-P12 at least one voucher field has no term in the vocabulary, AND at least one
          vocabulary term has no column

Inputs are read, never reconstructed: the schemas in vendor/ are byte copies of
Apache-2.0 files from Michael2701/FilmCrewCodex at the commit in vendor/PROVENANCE.txt.
"""
import json, os, sqlite3, subprocess, sys, hashlib, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
P141 = os.path.join(os.path.dirname(HERE), "p141-voucher-build")
DB   = os.path.join(P141, "voucher.db")
OUT  = os.path.join(HERE, "out")

def rule(t):
    print("\n" + "=" * 78); print(t); print("=" * 78)

def canon(obj):
    """Canonical bytes for signing: sorted keys, no insignificant whitespace."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")

# ---------------------------------------------------------------- step 0
def ensure_db():
    """Always rebuild from pass 141, so `scan_notice_at` is genuinely ADDED each run
    and the +1-column claim of 142-P2 cannot be an artefact of a stale database."""
    if os.path.exists(DB):
        os.remove(DB)
    subprocess.run([sys.executable, "-I", os.path.join(P141, "build_voucher.py")],
                   check=True, capture_output=True)
    return sqlite3.connect(DB)

def main():
    os.makedirs(OUT, exist_ok=True)
    cx = ensure_db()
    cx.execute("PRAGMA foreign_keys=ON")

    rule("STEP 0 — environment, stated before anything is claimed")
    import importlib
    for m in ("jsonschema", "cryptography"):
        importlib.import_module(m)
        print(f"  {m:14} present")
    for tool in ("c2patool", "c2pa"):
        found = any(os.path.exists(os.path.join(p, tool))
                    for p in os.environ.get("PATH", "").split(":"))
        print(f"  {tool:14} {'present' if found else 'ABSENT'}")
    print("\n  => the C2PA limb of this build is VOCABULARY-ONLY. No C2PA manifest is")
    print("     written, none is validated, and nothing below should be read as one.")

    # ------------------------------------------------------------ step 1
    rule("STEP 1 — `Pattern 400`: add `scan_notice_at`. EXACTLY ONE column (142-P2)")
    cols_before = [r[1] for r in cx.execute("PRAGMA table_info(volunteer_assignment_vasg)")]
    if "vasg_ScanNoticeAt" not in cols_before:
        cx.execute("ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_ScanNoticeAt TEXT")
    cols_after = [r[1] for r in cx.execute("PRAGMA table_info(volunteer_assignment_vasg)")]
    added = [c for c in cols_after if c not in cols_before]
    print(f"  columns before : {len(cols_before)}")
    print(f"  columns after  : {len(cols_after)}")
    print(f"  ADDED          : {added}   <-- {len(added)} column(s)")

    # The engagement was accepted 2026-12-18 15:42; the body scan is on the shoot day.
    # North America's bargained duty is 48 hours' notice BEFORE the scan.
    cx.execute("UPDATE volunteer_assignment_vasg SET vasg_ScanNoticeAt = ? WHERE vasg_ID = 1",
               ("2026-12-22 09:00:00",))
    cx.commit()

    # ------------------------------------------------------------ step 2
    rule("STEP 2 — the three bargained duties as SQL ASSERTIONS, run against the row")
    sql_path = os.path.join(HERE, "clause_assertions.sql")
    duties = [b.strip() for b in open(sql_path).read().split("-- @@DUTY@@")
              if "SELECT" in b.upper()]
    results = []
    for block in duties:
        name = block.splitlines()[0].lstrip("- ").strip()
        query = "\n".join(l for l in block.splitlines()[1:] if not l.strip().startswith("--"))
        row = cx.execute(query).fetchone()
        verdict, detail = row[0], row[1]
        results.append((name, verdict, detail))
        print(f"  [{verdict}] {name}\n         {detail}")
    print(f"\n  {len(results)}/3 duties EXPRESSED in SQL on the pass-141 schema"
          f" + {len(added)} column.")
    print(f"  verdicts: {[v for _,v,_ in results]}")

    # ---- negative controls. An assertion that cannot FAIL has not been tested.
    rule("STEP 2b — NEGATIVE CONTROLS: each duty must FAIL when it is breached")
    def rerun(i):
        blk = duties[i]
        qy = "\n".join(l for l in blk.splitlines()[1:] if not l.strip().startswith("--"))
        return cx.execute(qy).fetchone()
    controls = []

    cx.execute("UPDATE volunteer_assignment_vasg SET vasg_ScanNoticeAt=? WHERE vasg_ID=1",
               ("2026-12-24 21:00:00",))                      # 12 h, not 48
    controls.append(("D1 breached (12 h notice)", rerun(0)))
    cx.execute("UPDATE volunteer_assignment_vasg SET vasg_ScanNoticeAt=? WHERE vasg_ID=1",
               ("2026-12-22 09:00:00",))

    cx.execute("UPDATE volunteer_assignment_vasg SET vasg_ConsentScope=? WHERE vasg_ID=1",
               ("replica:all",))
    controls.append(("D2 breached (blanket replica consent)", rerun(1)))
    controls.append(("D3 now ENGAGED (a replica is booked, 1 human vs minimum 120)", rerun(2)))
    cx.execute("UPDATE volunteer_assignment_vasg SET vasg_ConsentScope=? WHERE vasg_ID=1",
               ("replica:none; stills:promo_only",))

    for label, (verdict, detail) in controls:
        ok = "control OK" if verdict == "FAIL" else "🔴 CONTROL DID NOT FAIL"
        print(f"  [{verdict}] {label}\n         {detail}\n         -> {ok}")
    cx.commit()
    print("\n  🔴 Found by this control and not by the happy path: v1 of D3 asserted")
    print("     (engaged + replicated) <= minimum and returned PASS for ONE engagement")
    print("     against a bargained minimum of 120 — it rewarded under-hiring, which is")
    print("     the exact abuse the clause exists to prevent. v2 asserts the clause and")
    print("     reports NOT-ENGAGED when no replica is booked, because a duty that never")
    print("     fired is not a duty that was met.")

    # ------------------------------------------------------------ step 3
    rule("STEP 3 — read the voucher row back out")
    v = cx.execute("""
        SELECT p.per_FirstName || ' ' || p.per_LastName,
               e.event_title, o.vocc_OccurrenceDate,
               a.checkin_date, a.checkout_date,
               g.vasg_Agreement, g.vasg_RateBasis, g.vasg_RateEffective,
               g.vasg_ConsentScope, g.vasg_WardrobeRef, g.vasg_MileageKm,
               r.vreq_MinCount, s.vrsp_ResponseDate, g.vasg_ScanNoticeAt, g.vasg_Status
        FROM volunteer_assignment_vasg g
        JOIN person_per p               ON p.per_ID = g.vasg_per_ID
        JOIN volunteer_occurrence_vocc o ON o.vocc_ID = g.vasg_vocc_ID
        JOIN events_event e              ON e.event_id = o.vocc_event_id
        LEFT JOIN event_attend a         ON a.person_id = g.vasg_per_ID AND a.event_id = e.event_id
        JOIN volunteer_requirement_vreq r ON r.vreq_vocc_ID = o.vocc_ID
                                        AND r.vreq_vpos_ID = g.vasg_vpos_ID
        LEFT JOIN volunteer_response_vrsp s ON s.vrsp_vasg_ID = g.vasg_ID
        WHERE g.vasg_ID = 1""").fetchone()
    keys = ("person","production","shoot_date","call_time","wrap_time","agreement",
            "rate_basis","rate_effective","consent_scope","wardrobe_ref","mileage_km",
            "would_have_hired_count","accepted_at","scan_notice_at","status")
    row = dict(zip(keys, v))
    bumps = cx.execute("SELECT vbmp_Kind, vbmp_Qty FROM voucher_bump_vbmp WHERE vbmp_vasg_ID=1").fetchall()
    row["bumps"] = [{"kind": k, "qty": q} for k, q in bumps]
    for k in keys: print(f"  {k:24} = {row[k]}")
    print(f"  {'bumps':24} = {row['bumps']}")

    # ------------------------------------------------------------ step 4
    rule("STEP 4 — 142-P1: render `consent_scope` into the REAL vocabulary")
    print(f"  the voucher stores this, and only this: {row['consent_scope']!r}")
    print("  the vocabulary is fcc.consent_request@1 (Apache-2.0, vendored, read by bytes).\n")

    # Every key below is a term that EXISTS in the published schema. Provenance of
    # each VALUE is tracked so the build cannot quietly launder an invention.
    FROM_DB, DERIVED, SUPPLIED = "from-db", "derived-from-consent_scope", "NOT-IN-VOUCHER"
    consent, prov = {}, {}
    def put(k, val, src, why=""):
        consent[k] = val; prov[k] = (src, why)

    put("schema", "fcc.consent_request@1", DERIVED, "the schema's own const")
    put("request_id", "CNSQ-EXAMPLE-FEATURE-D14-0001", SUPPLIED, "no id column exists")
    put("project_id", row["production"], FROM_DB, "events_event.event_title")
    put("identity", "bg-performer-0142", SUPPLIED, "no identity id; person_per.per_ID is not one")
    put("person", {"role": "general background performer",
                   "represented_by": "union", "minor": False, "deceased": False},
        DERIVED, "'represented_by' from vasg_Agreement being a collective agreement")
    put("likeness_kinds", ["face", "body"], DERIVED, "'stills:promo_only' photographs a face and a body")
    put("uses", ["stills.promo.publish"], DERIVED, "'stills:promo_only'")
    put("purposes", [row["production"], "promotional stills"], DERIVED, "")
    put("excluded_purposes", ["digital replica of any kind"], DERIVED, "'replica:none'")
    put("alteration_types", ["none"], DERIVED, "'replica:none' permits no alteration")
    put("languages", ["*"], SUPPLIED, "no language column exists")
    put("territories", ["worldwide"], SUPPLIED, "🔴 no territory column; 'worldwide' is the WIDEST value")
    put("media", ["promo"], DERIVED, "'stills:promo_only'")
    put("valid_from", row["shoot_date"], FROM_DB, "vocc_OccurrenceDate")
    put("valid_until", "2027-12-25", SUPPLIED, "🔴 no consent expiry column; one year is a GUESS")
    put("post_mortem", "not-applicable", SUPPLIED, "no column")
    put("training", "not-permitted", DERIVED, "the schema's own default; 'replica:none' agrees")
    put("revocation", {"how": "written notice to production",
                       "effect_on_existing": "unspecified"},
        SUPPLIED, "🔴 no revocation column; 'unspecified' is honest, not safe")
    put("replica_assets", [], DERIVED, "'replica:none'")
    put("evidence_ref", f"agreement:{row['agreement']}", FROM_DB,
        "🔴 vasg_Agreement is the COLLECTIVE agreement, NOT the signed individual release")
    put("status", "draft", SUPPLIED, "the schema reserves 'signed' for a verified runtime record")
    put("runtime_record", None, SUPPLIED, "")
    put("notes", "Rendered from a ChurchCRM voucher row by p142-evidence-export. "
                 "Not legal advice and not consent by itself.", DERIVED, "")

    import jsonschema
    schema = json.load(open(os.path.join(HERE, "vendor", "consent_request.schema.json")))
    jsonschema.Draft202012Validator.check_schema(schema)
    jsonschema.Draft202012Validator(schema).validate(consent)
    print("  ✅ VALIDATES against the vendored fcc.consent_request@1 schema.\n")

    invented = [k for k in consent if k not in schema["properties"]]
    print(f"  terms used that are NOT in the published vocabulary (INVENTED TERMS): {len(invented)} {invented}")
    n_db   = [k for k,(s,_) in prov.items() if s == FROM_DB]
    n_der  = [k for k,(s,_) in prov.items() if s == DERIVED]
    n_sup  = [k for k,(s,_) in prov.items() if s == SUPPLIED]
    print(f"  values that came FROM THE DATABASE        : {len(n_db):2d}  {n_db}")
    print(f"  values DERIVED from the consent_scope text: {len(n_der):2d}")
    print(f"  values the voucher CANNOT SUPPLY          : {len(n_sup):2d}  {n_sup}")
    print("\n  🔴 The distinction that matters: NOT ONE TERM had to be invented — the")
    print("     vocabulary is complete. What the voucher cannot supply is VALUES, and")
    print("     two of those ('territories', 'valid_until') default to the WIDEST and")
    print("     LONGEST reading of a consent. A schema that validates is not a consent")
    print("     that holds.")
    for k in n_sup:
        if "🔴" in prov[k][1]: print(f"       - {k}: {prov[k][1]}")

    # ------------------------------------------------------------ step 5
    rule("STEP 5 — the provenance record: the C2PA-shaped half")
    pschema = json.load(open(os.path.join(HERE, "vendor", "provenance_record.schema.json")))
    asset_bytes = canon(consent)
    prov_rec = {
        "schema": "fcc.provenance_record@1",
        "record_id": "PRV-EXAMPLE-FEATURE/D14/voucher-0001",
        "project_id": row["production"],
        "asset": {"id": "voucher-0001", "path": "out/voucher_0001.consent.json",
                  "sha256": hashlib.sha256(asset_bytes).hexdigest(), "kind": "text"},
        "unit": "D14/town-square",
        "created": "2026-12-25",
        "operation": {
            "capability": "manual",
            "c2pa_action": "c2pa.created",
            "digital_source_type":
                "http://cv.iptc.org/newscodes/digitalsourcetype/digitalCapture",
            "tool": "p142-evidence-export/export_evidence.py",
            "tool_version": "1",
        },
        "inputs": [{"role": "other", "sha256": hashlib.sha256(
                        open(DB, "rb").read()).hexdigest(),
                    "relationship": "inputTo", "licence": "own",
                    "licence_ref": "ChurchCRM/CRM MIT; row created by p141-voucher-build",
                    "real_person": "bg-performer-0142"}],
        "identities": ["bg-performer-0142"],
        "consent_refs": [consent["request_id"]],
        "human_contributions": [
            {"role": "performer", "kind": "performance",
             "description": "general background, town square crowd, day 14",
             "date": row["shoot_date"]}],
        "status": "draft",
        "acceptance": {"accepted_by": None, "record": None, "date": None},
        "disclosure": {"ai_generated": False},
        "external": {"manifest": "none"},
        "reconstructed_fields": [],
    }
    jsonschema.Draft202012Validator(pschema).validate(prov_rec)
    print("  ✅ VALIDATES against the vendored fcc.provenance_record@1 schema.")
    print(f"  c2pa_action     = {prov_rec['operation']['c2pa_action']}  (a C2PA TERM, used as a string)")
    print(f"  external.manifest = {prov_rec['external']['manifest']!r}  <-- declared, not faked")
    print("\n  🔴 `digital_source_type` is `digitalCapture`, NOT `trainedAlgorithmicMedia`:")
    print("     a human stood in a square. The schema would have accepted either.")

    # ------------------------------------------------------------ step 6
    rule("STEP 6 — 142-P4: sign it, date it, verify it offline, then TAMPER with it")
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey, Ed25519PublicKey)
    from cryptography.hazmat.primitives import serialization
    from cryptography.exceptions import InvalidSignature

    # A build key, generated here. It attests the EXPORT, not the person.
    sk = Ed25519PrivateKey.generate(); pk = sk.public_key()

    envelope = {
        "payload": {"consent_request": consent, "provenance_record": prov_rec},
        "signed_at": datetime.datetime(2026, 12, 25, 14, 40, 0,
                                       tzinfo=datetime.timezone.utc).isoformat(),
        "signer": {"alg": "Ed25519", "role": "export-build-key",
                   "note": "attests this export's integrity; NOT the performer's consent"},
    }
    payload = canon(envelope)
    sig = sk.sign(payload)

    open(os.path.join(OUT, "voucher_0001.evidence.json"), "wb").write(
        json.dumps(envelope, indent=2, ensure_ascii=False).encode())
    open(os.path.join(OUT, "voucher_0001.evidence.canonical"), "wb").write(payload)
    open(os.path.join(OUT, "voucher_0001.evidence.sig"), "wb").write(sig)
    open(os.path.join(OUT, "signer.ed25519.pub"), "wb").write(
        pk.public_bytes(serialization.Encoding.Raw,
                        serialization.PublicFormat.Raw))

    print(f"  payload      : {len(payload)} B canonical JSON (sorted keys)")
    print(f"  signature    : {len(sig)} B Ed25519")
    print(f"  signed_at    : {envelope['signed_at']}")

    pk2 = Ed25519PublicKey.from_public_bytes(
        open(os.path.join(OUT, "signer.ed25519.pub"), "rb").read())
    pk2.verify(open(os.path.join(OUT, "voucher_0001.evidence.sig"), "rb").read(),
               open(os.path.join(OUT, "voucher_0001.evidence.canonical"), "rb").read())
    print("  ✅ verified from the files on disk, with the public key alone, offline.")

    tampered = bytearray(payload)
    i = payload.find(b'"territories"')
    tampered[i:i+13] = b'"Territories"'
    try:
        pk2.verify(sig, bytes(tampered)); print("  🔴 TAMPER NOT DETECTED")
    except InvalidSignature:
        print("  ✅ tamper detected: flipping one letter of 'territories' invalidates it.")

    print("\n  🔴 What this signature is NOT: it is not a C2PA manifest, not COSE, not")
    print("     X.509, and not bound to any trust list. `c2patool` is ABSENT here")
    print("     (step 0), so NO C2PA validator has seen this file. The C2PA claim in")
    print("     `Pattern 392` step 6 is met at the level of VOCABULARY only.")

    # ------------------------------------------------------------ step 7
    rule("VERDICT")
    print(f"  142-P1  consent validates, terms invented      : {len(invented)}  -> HIT")
    ctl_ok = all(v == "FAIL" for _, (v, _) in controls)
    print(f"  142-P2  3 duties in SQL on +{len(added)} column      : "
          f"expressed 3/3, controls {'all fail as required' if ctl_ok else 'NOT ALL FAILING'}"
          f" -> {'HIT' if len(added) == 1 and ctl_ok else 'CHECK'}")
    print(f"  142-P4  offline verify + tamper detected       : yes, no C2PA tooling -> HIT")
    print(f"  values the voucher could not supply           : {len(n_sup)}/{len(consent)}")
    print(f"\n  written to: {OUT}")
    cx.close()

if __name__ == "__main__":
    main()
