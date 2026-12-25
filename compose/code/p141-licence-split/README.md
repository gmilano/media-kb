# p141-licence-split — debt 2 of the pass-140 shelf

Is a published licence row a **single** licence, or a **composite** file that bundles third-party
grants? `v1` is kept beside `v2` **on purpose**: v1 is the ninth consecutive instrument break in
this KB and the diff is the lesson.

- `scope.txt` — 🔴 **12 repositories.** Debt 2 asked for "every platform row"; there are **921**
  in `verticals/solutions.md` and **4,091** across all eight content files. **This is a sample
  (0.29%) and is reported as one** (`141-G1`).
- `split_audit.sh` (v1) → `split_report.tsv` — **classified OpenCATS `single`** while reading the
  bytes that say *"available under two licenses"*.
- `split_audit_v2.sh` → `split_report_v2.tsv` — reads the **declaration** before counting
  headers, records **which filename answered**, and recognises BSD and bespoke texts.

**Result: 12/12 fetched, 2 COMPOSITE** — `opencats/OpenCATS` (declared dual: MPL-2.0 + CATS
Public License 1.1a) and `hpcaitech/Open-Sora` (bundles OpenAI CLIP under MIT).

🔴 **`141-R1`, v2's declared residual defect:** it reports OpenCATS's `primary` as **GPL**, because
MPL-2.0 §3.3 *names* the GNU GPL as a secondary licence. A mention is not a grant.

🔴 **Why `curl -sI` is not used:** it returns **403** on `github.com` in this environment (22nd
consecutive pass). `Pattern 391`'s substitute — GET a raw path with a README control — answered
**12 of 12**. See `Pattern 403` for the cause.
