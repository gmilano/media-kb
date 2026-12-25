#!/usr/bin/env python3
"""Pass 144 — 144-P5: the FRESHNESS rule, scored separately from the issuer.

Pass 143 produced three verdicts: VALID / REVOKED / TAMPERED. A status list
served over a network adds a fourth, because a correctly-signed list can be
STALE -- and staleness is the one verdict whose threshold no statute supplies.

This program is deliberately NOT the service. The `max_age` below is a policy
choice made by the relying party, and the whole point of the measurement is
that nothing on this plane tells the relying party what to choose.
"""
import json, os, datetime, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(HERE, "out")
UTC  = datetime.timezone.utc
NOW  = datetime.datetime(2026, 12, 25, 16, 0, 5, tzinfo=UTC)   # 5 s after publication
CONSENT = "CNSQ-EXAMPLE-FEATURE-D14-0001"

def rule(t):
    print("\n" + "=" * 78); print(t); print("=" * 78)

def verify(name, body, sig, pk, max_age_seconds):
    """Four verdicts. max_age_seconds=None means 'no freshness rule at all'."""
    try:
        Ed25519PublicKey.from_public_bytes(pk).verify(sig, body)
    except InvalidSignature:
        return "TAMPERED", "signature over the served bytes does not verify"
    doc = json.loads(body)
    as_of = datetime.datetime.fromisoformat(doc["as_of"])
    age = (NOW - as_of).total_seconds()
    if max_age_seconds is not None and age > max_age_seconds:
        return "STALE", f"list is {int(age)}s old, policy allows {max_age_seconds}s"
    revoked = {r["consent_id"] for r in doc["revoked"]}
    if CONSENT in revoked:
        return "REVOKED", f"consent present in a list {int(age)}s old"
    return "VALID", f"consent absent from a list {int(age)}s old"

def main():
    pk = open(os.path.join(OUT, "signer.ed25519.pub"), "rb").read()
    fresh = open(os.path.join(OUT, "served_status.json"), "rb").read()
    fresh_sig = open(os.path.join(OUT, "served_status.sig"), "rb").read()
    replay = open(os.path.join(OUT, "served_status_replay.json"), "rb").read()
    replay_sig = open(os.path.join(OUT, "served_status_replay.sig"), "rb").read()

    MAX_AGE = 3600          # one hour. A POLICY. Nothing supplied it. See below.

    rule("CASE [A] — fresh list, consent revoked")
    v, why = verify("fresh", fresh, fresh_sig, pk, MAX_AGE); print(f"  {v}: {why}")
    a = v

    rule("CASE [B] — REPLAY: a correctly-signed list from BEFORE the revocation")
    print("  The bytes are authentic. The signature verifies. The list simply")
    print("  predates the withdrawal, so it does not contain it.")
    v_no, why_no = verify("replay", replay, replay_sig, pk, None)
    print(f"\n  verifier with NO freshness rule : {v_no}: {why_no}")
    v_yes, why_yes = verify("replay", replay, replay_sig, pk, MAX_AGE)
    print(f"  verifier WITH max_age={MAX_AGE}s   : {v_yes}: {why_yes}")

    rule("CASE [C] — mutated list (one byte), freshness rule irrelevant")
    bad = bytearray(fresh); bad[20] ^= 0x01
    v_t, why_t = verify("tampered", bytes(bad), fresh_sig, pk, MAX_AGE)
    print(f"  {v_t}: {why_t}")

    rule("CASE [D] — forged signature over an authentic-looking fresh list")
    v_f, why_f = verify("forged", fresh, b"\x00" * 64, pk, MAX_AGE)
    print(f"  {v_f}: {why_f}")

    rule("RESULT")
    print(f"  four verdicts, four distinguishable: {a} / {v_yes} / {v_t} / {v_f}")
    print(f"  pass 143 shipped THREE (VALID/REVOKED/TAMPERED). STALE is the fourth,")
    print(f"  and it is the ONLY one that needs a NUMBER chosen by the relying party.")
    print()
    print(f"  144-P5 MEASURED: the same authentic artefact reads {v_no} to a verifier")
    print(f"  with no freshness rule and {v_yes} to one with max_age={MAX_AGE}s.")
    print(f"  The difference between accepting and refusing a REVOKED consent is")
    print(f"  entirely the policy number -- which is the finding, not the transport.")
    ok = (a == "REVOKED" and v_no == "VALID" and v_yes == "STALE"
          and v_t == "TAMPERED" and v_f == "TAMPERED")
    print(f"\n  all four verdicts as specified: {ok}")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
