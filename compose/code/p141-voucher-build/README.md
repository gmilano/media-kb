# p141-voucher-build — the pass that discharged `G66-7`

**What this is.** The first thing this KB has ever RUN against a real artefact, after 35
consecutive passes of `G66-7` ("nothing deployed or tested against a real system; everything
catalogued by bytes, metadata and read files").

It takes `Pattern 392` — the voucher of record, specified by pass 140 and never built — and
executes it against **`ChurchCRM/CRM` (MIT, 1,029★, pushed daily)**, the base that pattern names.

## Run it

```sh
git clone --depth 1 https://github.com/ChurchCRM/CRM /tmp/churchcrm
python3 -I extract_ddl.py /tmp/churchcrm/src/mysql/install/Install.sql schema_sqlite.sql
python3 -I build_voucher.py            # writes voucher.db beside this file
```

`output.txt` is the transcript of the run that produced `Pattern 399`. `voucher.db` is NOT
committed — it is a build artefact and regenerates in under a second.

## What it establishes, and what it does not

**Establishes:** what the twelve fields of `Pattern 392` step 5 cost on an adopted MIT base.
Answer: **6 of 12 already exist**, 6 close with `ALTER TABLE … ADD COLUMN`, and **1 (`bumps[]`)
forces a new table**, because it is a repeating group and ChurchCRM's custom-field mechanism
(`src/ChurchCRM/Service/CustomFieldService.php:695`) adds **columns**, not rows.

**Does NOT establish that ChurchCRM runs.** 🔴 **This executes on SQLite, not MySQL** — no MySQL
engine or Docker daemon is available in this environment. `extract_ddl.py` prints **every one of
the 91 transformations** it applies so the translation is auditable: `enum` → `TEXT` + `CHECK`
with the domain preserved verbatim, `datetime`/`date` → `TEXT`, integer widths → `INTEGER`,
per-column `CHARACTER SET`/`COLLATE` stripped, inline `KEY`/`INDEX` dropped as indexes rather
than constraints, `AUTO_INCREMENT` dropped.

**Every `CHECK` domain and every `FOREIGN KEY` survives the translation**, which is what the test
depends on: the run rejects a bump against a non-existent engagement (`FOREIGN KEY constraint
failed`) and an out-of-domain bump kind (`CHECK constraint failed`).

## The two failures that were findings (`Pattern 402`)

1. `NOT NULL constraint failed: volunteer_ministry_vmin.vmin_CreatedDate` — five tables carry
   required columns with no default, invisible when reading DDL for structure.
2. `no such table: main.group_grp` — **`volunteer_team_vtem` has a foreign key into the GROUPS
   model and `events_event` into `event_types`.** Neither appeared in any grep. The FK closure in
   `extract_ddl.py` was computed from **the engine's refusals**, not from reading the file.
