#!/usr/bin/env python3
"""Pass 144 — shelf debt 2: the consent status list as a SERVICE, not a file.

Pass 143 shipped `consent_status_list.json`: a 244-byte signed artefact that made
offline verification survive while self-contained verification died. The shelf
asked for the next thing the obligation actually needs: an ENDPOINT, and the
freshness rule a verifier applies to what the endpoint returns.

Under test:
  144-P4  a conformant status endpoint costs <= 1 table beyond
          `consent_revocation_vrev`
  144-P5  the hard part is the FRESHNESS rule, not the transport: no statute or
          standard on this plane supplies the staleness window, so a verifier's
          `max_age` is a POLICY and not a conformance item

Run:  python3 -I status_service.py
No web framework: py-flask is ABSENT in this environment, py-http.server is PRESENT.
"""
import json, os, sqlite3, subprocess, sys, datetime, threading, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
P141 = os.path.join(CODE, "p141-voucher-build")
DB   = os.path.join(HERE, "status.db")
OUT  = os.path.join(HERE, "out")
UTC  = datetime.timezone.utc

def rule(t):
    print("\n" + "=" * 78); print(t); print("=" * 78)

def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()

# --------------------------------------------------------------------- schema
def build_db():
    """Rebuild from pass 141's base so the DDL cost measured is THIS pass's."""
    if os.path.exists(DB): os.remove(DB)
    subprocess.run([sys.executable, "-I", os.path.join(P141, "build_voucher.py")],
                   check=True, capture_output=True)
    src = os.path.join(P141, "voucher.db")
    cx = sqlite3.connect(DB)
    cx.executescript("".join(sqlite3.connect(src).iterdump()))
    # pass 143's table, carried in unchanged -- it is the baseline, not a cost.
    cx.execute("""CREATE TABLE consent_revocation_vrev (
        vrev_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        vrev_ConsentID TEXT NOT NULL,
        vrev_RevokedOn TEXT NOT NULL,
        vrev_Scope TEXT NOT NULL DEFAULT 'all',
        vrev_EffectOnExisting TEXT NOT NULL DEFAULT 'delete_existing',
        vrev_DeletionDue TEXT)""")
    cx.commit()
    return cx

def count_tables(cx):
    return [r[0] for r in cx.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]

# ------------------------------------------------------------------- the list
def build_list(cx, as_of):
    rows = cx.execute("""SELECT vrev_ConsentID, vrev_RevokedOn, vrev_Scope,
                                vrev_EffectOnExisting, vrev_DeletionDue
                         FROM consent_revocation_vrev ORDER BY vrev_ConsentID""").fetchall()
    return {
        "schema": "fcc.consent_status_list@local",
        "as_of": as_of.isoformat(),
        "revoked": [{"consent_id": r[0], "revoked_on": r[1], "scope": r[2],
                     "effect_on_existing": r[3], "deletion_due": r[4]} for r in rows],
    }

def main():
    os.makedirs(OUT, exist_ok=True)
    cx = build_db()

    rule("STEP 0 — the baseline, stated before any cost is claimed")
    base = count_tables(cx)
    print(f"  tables after pass 141 base + pass 143's consent_revocation_vrev: {len(base)}")
    print(f"  consent_revocation_vrev present: {'consent_revocation_vrev' in base}")

    # one revocation to serve
    cx.execute("""INSERT INTO consent_revocation_vrev
                  (vrev_ConsentID, vrev_RevokedOn, vrev_Scope,
                   vrev_EffectOnExisting, vrev_DeletionDue)
                  VALUES (?,?,?,?,?)""",
               ("CNSQ-EXAMPLE-FEATURE-D14-0001", "2026-12-25", "all",
                "delete_existing", "2027-01-24"))
    cx.commit()

    # ------------------------------------------------------------------ 144-P4
    rule("STEP 1 — 144-P4: what does an ENDPOINT cost, in tables?")
    print("  A list SIGNED ON DEMAND with a fresh `as_of` needs no new state: it is")
    print("  a pure function of consent_revocation_vrev + the clock. Cost so far: 0.")
    print()
    print("  But a verifier that applies a freshness rule can be attacked by REPLAY:")
    print("  an intermediary serves a correctly-signed list whose `as_of` predates the")
    print("  revocation. To detect that, the issuer must be able to say what it has")
    print("  ALREADY published -- which is state the revocation table does not hold.")
    cx.execute("""CREATE TABLE consent_status_publication_vpub (
        vpub_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        vpub_AsOf TEXT NOT NULL,
        vpub_Digest TEXT NOT NULL,
        vpub_Signature TEXT NOT NULL)""")
    cx.commit()
    after = count_tables(cx)
    added = sorted(set(after) - set(base))
    print(f"\n  tables added by the SERVICE: {len(added)} -> {added}")
    print(f"  144-P4 ({'HIT' if len(added) <= 1 else 'REFUTED'}): endpoint costs "
          f"{len(added)} table beyond consent_revocation_vrev")

    # ------------------------------------------------------------- the service
    sk = Ed25519PrivateKey.generate()
    pk = sk.public_key().public_bytes(serialization.Encoding.Raw,
                                      serialization.PublicFormat.Raw)
    open(os.path.join(OUT, "signer.ed25519.pub"), "wb").write(pk)

    now = datetime.datetime(2026, 12, 25, 16, 0, 0, tzinfo=UTC)
    fresh = build_list(cx, now)
    stale = build_list(cx, now - datetime.timedelta(hours=72))
    stale["revoked"] = []          # the replay: a list from BEFORE the revocation
    served = {"/status": fresh, "/status/replay": stale}
    signed = {}
    for path, body in served.items():
        b = canon(body)
        signed[path] = (b, sk.sign(b))
        cx.execute("INSERT INTO consent_status_publication_vpub "
                   "(vpub_AsOf, vpub_Digest, vpub_Signature) VALUES (?,?,?)",
                   (body["as_of"], __import__("hashlib").sha256(b).hexdigest(),
                    sk.sign(b).hex()))
    cx.commit()

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path not in signed:
                self.send_response(404); self.end_headers(); return
            b, sig = signed[self.path]
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("X-Status-Signature", sig.hex())
            self.send_header("Content-Length", str(len(b)))
            self.end_headers(); self.wfile.write(b)
        def log_message(self, *a): pass

    srv = HTTPServer(("127.0.0.1", 0), H)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    rule("STEP 2 — the endpoint is UP and answering")
    for path in served:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}") as r:
            body = r.read()
            print(f"  GET {path:16} {r.status}  {len(body)} B  "
                  f"as_of={json.loads(body)['as_of']}  revoked={len(json.loads(body)['revoked'])}")
            open(os.path.join(OUT, f"served{path.replace('/','_')}.json"), "wb").write(body)
            open(os.path.join(OUT, f"served{path.replace('/','_')}.sig"), "wb").write(
                bytes.fromhex(r.headers["X-Status-Signature"]))

    print(f"\n  transport: python3 http.server, {len(signed)} routes, "
          f"signature in an HTTP header. Lines of transport code: ~12.")
    srv.shutdown()
    with open(os.path.join(OUT, "port.txt"), "w") as f: f.write(str(port))
    print("\n  144-P5, first limb: the TRANSPORT was the easy half. Measured above.")
    print("  The freshness rule is scored by verify_freshness.py, which is a")
    print("  SEPARATE program on purpose -- the policy does not belong to the issuer.")

if __name__ == "__main__":
    main()
