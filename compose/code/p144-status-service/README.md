# p144-status-service — the consent status list as a SERVICE

Shelf debt 2 of pass 144. Pass 143 shipped the status list as a **244-byte signed file** and proved
that a revocable consent cannot be a self-contained export. A file is not the obligation —
**availability is**, and availability brings a number nothing supplies.

## Run

```
python3 -I status_service.py      # builds the schema, measures the cost, serves the list
python3 -I verify_freshness.py    # applies the freshness rule; exit 0 iff all four verdicts hold
```

`py-flask` is **ABSENT** in this environment; `py-http.server` is **PRESENT**, and the whole
transport is ~12 lines.

## What it measured

- **`144-P4` HIT — the endpoint costs exactly 1 table** (`consent_status_publication_vpub`) beyond
  pass 143's `consent_revocation_vrev`. A list **signed on demand** needs **zero** new state; the one
  table exists only to detect the **replay** that the freshness rule itself creates.
- **`144-P5` HIT — the freshness rule is the hard part.** A **correctly signed** list whose `as_of`
  predates the withdrawal reads **`VALID`** to a verifier with no freshness rule and **`STALE`** to
  one with `max_age=3600s`. **The difference between accepting and refusing a revoked consent is
  entirely the policy number**, and no statute or standard reached supplies it — the W3C Bitstring
  Status List v1.1 working draft names the *mechanism* (revocation vs suspension) and not the *window*.

## Four verdicts, not three

| Case | Verdict |
|---|---|
| fresh list, consent revoked | `REVOKED` |
| replay, no freshness rule | 🔴 `VALID` — the signature verifies and the answer is wrong |
| replay, `max_age=3600s` | `STALE` |
| one byte mutated / forged signature | `TAMPERED` |

`verify_freshness.py` is a **separate program from the issuer on purpose**: the policy does not
belong to the party being checked.

## 🔴 Declared

The signing key is **generated per run** (`142-R3`, `143-R4`): the committed `.canonical`/`.sig`/
`.pub` sets are internally consistent and independently verifiable, and re-running replaces them.
They attest **integrity**, never consent. **No C2PA manifest is written or validated** — `c2patool`
is ABSENT and `c2pa.org` does not resolve. 🔴 **`144-G2`: there is no `suspension` (reversible
withdrawal) here; `consent_revocation_vrev` has no un-revoke.**
