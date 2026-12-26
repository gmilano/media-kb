# `166-G2` — the Eurostat attempt, and why this directory holds no data

**Attempted, not deferred.** Nomination 4 of pass 167 said a third deferral must be recorded as a
decision. It was probed; the channel refused.

```
$ B=https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data
$ curl -s -m 45 -o real.json -w '%{http_code}' "$B/isoc_eb_ai?format=JSON&lang=EN&time=2024"   -> 000, 0 B
$ curl -s -m 45 -o inv.json  -w '%{http_code}' "$B/isoc_eb_zzzznotreal?format=JSON&lang=EN"    -> 000, 0 B
$ curl -s -m 45 -o toc.txt   -w '%{http_code}' ".../catalogue/rss/en/isoc.rss"                 -> 000, 0 B

[agent-proxy] While this command ran, 3 connections through the agent proxy failed:
- ec.europa.eu:443 - connect_rejected, HTTP 403 (this session's network settings don't allow this host) x3
```

**A real path and an invented path returned the identical `000`**, which is the `165-R14` signature —
and this is the **fourth** reproduction and the **first where the blocker names itself**. A `000` here
is a documented **network-policy refusal**, never a 404 and never a zero.

🔴 **Never use `curl -sI` to diagnose this** (`164-R11`): through a CONNECT proxy its first header line
is the proxy's, not the origin's.

## What was established anyway, by secondary sources, and what it cost the gap

1. The media-section headline moved to **~70.7 %** (Dec 2026) against an EU business average of
   **32.5 %**. The **56.20 %** this KB carried for three passes is the **Dec 2025** vintage.
2. **NACE Rev. 2.1** creates a *new* section **J** — *"Publishing, broadcasting, and content production
   and distribution activities"* — containing divisions 58, 59, 60. Comparing J across vintages is
   `163-R2` by construction, and the new J is **closer** to a media figure than the old.
3. The **4-digit cut still does not exist**: the table remains built on the **[J58-J60] aggregate**, so
   the publishing residue cannot be priced from the published series at all. **The gap's answer is
   structural.**

## `168-R13` — the captor that would have manufactured an answer

**`58.2` is simultaneously a NACE code and a percentage value in the same dataset family.** Pages in
this series show **Germany = 58.2** and **58.6** as *percentages of enterprises*, not as division 58.2.
A probe for `"58.2"` in these tables returns **Germany's value** — and this KB has spent three passes
naming "58.2 Software publishing" as the contaminant. **Unusable as a search token.**
