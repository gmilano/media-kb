#!/usr/bin/env python3
"""Independent verifier for the committed export. Reads ONLY the three files in
out/ — no database, no network, no C2PA tooling. This is the whole point of
`Pattern 392` step 6: the evidence must stand up away from the system that made it.

    python3 -I verify_export.py

Exit 0 = signature valid. Exit 1 = invalid.
"""
import os, sys, json
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
payload = open(os.path.join(OUT, "voucher_0001.evidence.canonical"), "rb").read()
sig     = open(os.path.join(OUT, "voucher_0001.evidence.sig"), "rb").read()
pub     = open(os.path.join(OUT, "signer.ed25519.pub"), "rb").read()

try:
    Ed25519PublicKey.from_public_bytes(pub).verify(sig, payload)
except InvalidSignature:
    print("INVALID — the payload does not match the signature."); sys.exit(1)

env = json.loads(payload)
c = env["payload"]["consent_request"]
print("VALID")
print(f"  signed_at        {env['signed_at']}")
print(f"  signer           {env['signer']['alg']} / {env['signer']['role']}")
print(f"  consent schema   {c['schema']}")
print(f"  identity         {c['identity']}")
print(f"  likeness_kinds   {c['likeness_kinds']}")
print(f"  alteration_types {c['alteration_types']}")
print(f"  training         {c['training']}")
print(f"  territories      {c['territories']}   <-- widest value; no column behind it")
print(f"  valid_until      {c['valid_until']}         <-- a guess; no column behind it")
print(f"  evidence_ref     {c['evidence_ref']}")
print("  🔴 this verifies INTEGRITY of the export. It does not verify that the")
print("     person consented. `status` is 'draft' and `evidence_ref` points at a")
print("     COLLECTIVE agreement, not an individual signed release.")
