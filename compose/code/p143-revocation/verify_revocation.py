#!/usr/bin/env python3
"""Independent verifier for pass 143. Reads out/ ONLY -- no database, no network.

It answers THREE questions, and the point of the exercise is that they are three
and not two:
    1. are the export's bytes intact?            (signature)
    2. is the consent still in force?            (status list)
    3. can question 2 be answered from the export alone?   (no -- and that is the finding)

143-P5: tamper and revocation must be DISTINGUISHABLE in this output.
"""
import json, os, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(HERE, "out")

def load(n, mode="rb"):
    return open(os.path.join(OUT, n), mode).read()

def check(export_bytes, sig, pub, status_list_bytes, sl_sig, label):
    """Returns one of: TAMPERED / REVOKED / VALID, plus the reason."""
    pk = Ed25519PublicKey.from_public_bytes(pub)

    # Q1 — integrity of the export.
    try:
        pk.verify(sig, export_bytes)
    except InvalidSignature:
        return "TAMPERED", "export signature does not verify: the bytes were altered"

    # Q1b — integrity of the status list. A revocation channel you cannot
    # authenticate is a channel an adversary can silence.
    try:
        pk.verify(sl_sig, status_list_bytes)
    except InvalidSignature:
        return "TAMPERED", "STATUS LIST signature does not verify"

    payload = json.loads(export_bytes)
    rc = payload.get("revocation_check")
    if not rc:
        return "VALID", ("export is intact but carries NO revocation_check: "
                         "it is unrevocable by construction")

    # Q2 — is it contradicted?
    sl = json.loads(status_list_bytes)
    hit = [r for r in sl.get("revoked", [])
           if r.get("consent_id") == rc.get("consent_id")]
    if hit:
        r = hit[0]
        return "REVOKED", (f"signature INTACT, but consent {rc['consent_id']} was "
                           f"revoked on {r['revoked_on']} (scope={r['scope']}, "
                           f"effect_on_existing={r['effect_on_existing']}, "
                           f"deletion_due={r['deletion_due']})")
    return "VALID", f"intact and not present on the status list as of {sl.get('as_of')}"

def main():
    pub = load("signer.ed25519.pub")
    exp = load("consent_0001.export.canonical")
    sig = load("consent_0001.export.sig")
    slb = load("consent_status_list.canonical")
    sls = load("consent_status_list.sig")

    print("=" * 78)
    print("INDEPENDENT VERIFIER — reads out/ only. No DB. No network. No C2PA tooling.")
    print("=" * 78)

    # --- case A: intact export, status list that contains the revocation
    v, why = check(exp, sig, pub, slb, sls, "A")
    print(f"\n[A] export as shipped, against the CURRENT status list")
    print(f"    verdict : {v}\n    reason  : {why}")

    # --- case B: the same export against an EMPTY status list (as it was at signing)
    empty = json.dumps({"schema": "fcc.consent_status_list@local",
                        "as_of": "2026-12-25T15:40:00+00:00", "revoked": []},
                       sort_keys=True, separators=(",", ":")).encode()
    # unsigned on purpose: shows an unauthenticated channel is rejected, not trusted
    v2, why2 = check(exp, sig, pub, empty, sls, "B")
    print(f"\n[B] same export, against an UNSIGNED/forged empty status list")
    print(f"    verdict : {v2}\n    reason  : {why2}")

    # --- case C: tampered export, current status list
    bad = bytearray(exp)
    i = bad.find(b"worldwide")
    bad[i:i+9] = b"worldwid3"
    v3, why3 = check(bytes(bad), sig, pub, slb, sls, "C")
    print(f"\n[C] export with ONE letter of `territories` flipped")
    print(f"    verdict : {v3}\n    reason  : {why3}")

    print("\n" + "=" * 78)
    print("143-P5 — are tamper and revocation DISTINGUISHABLE?")
    print("=" * 78)
    verdicts = {"A": v, "B": v2, "C": v3}
    print(f"  verdicts: {verdicts}")
    distinct = v != v3 and v in ("REVOKED",) and v3 in ("TAMPERED",)
    print(f"  -> {'HIT' if distinct else 'REFUTED'}: "
          f"a revoked-but-intact export reports {v}; a mutated one reports {v3}.")

    print("\n" + "=" * 78)
    print("🔴 THE COST, stated plainly — this is what pass 143 actually found")
    print("=" * 78)
    print("""  Pass 142 closed with: "verified from the files on disk, with the PUBLIC KEY
  ALONE, offline." That sentence is true of an UNREVOCABLE consent and false of a
  revocable one.

  Case [B] is the proof. The export's own bytes still say `status: active`, and
  they are correctly signed. Nothing inside the file is wrong. The file simply
  cannot answer the question, because the answer changed after it was written.

  A revocable consent therefore needs TWO signed artefacts and a freshness rule,
  which is certificate-revocation semantics (CRL/OCSP) arriving by the same logic
  in a different industry. Offline verification SURVIVES -- the status list is
  itself signed and needs no network -- but self-contained verification does not.

  An export that is handed over ALONE is, by construction, an export whose
  revocation status cannot be checked. That is a product boundary, not a bug,
  and it belongs in any proposal that promises a performer a right to withdraw.""")

if __name__ == "__main__":
    main()
