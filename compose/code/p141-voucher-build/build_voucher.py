#!/usr/bin/env python3
"""Pass 141 — discharge `G66-7` by RUNNING `Pattern 392` instead of specifying it.

Loads ChurchCRM's real schema (translated by extract_ddl.py) into a real engine,
then attempts to express the twelve fields of `Pattern 392` step 5 as an actual
engagement record, with foreign keys ON.

The question under test (`141-P1`): can the voucher be expressed against the
existing people/events model WITHOUT ADDING A TABLE?
"""
import sqlite3, sys, os, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "voucher.db")

# Pattern 392 step 5, verbatim — the twelve fields, and where (if anywhere) the
# REAL ChurchCRM schema already puts them.
FIELDS = [
    ("person_ref",              "volunteer_assignment_vasg.vasg_per_ID -> person_per.per_ID"),
    ("production_ref",          "volunteer_occurrence_vocc.vocc_event_id -> events_event.event_id"),
    ("shoot_date",              "volunteer_occurrence_vocc.vocc_OccurrenceDate"),
    ("call_time",               "event_attend.checkin_date"),
    ("wrap_time",               "event_attend.checkout_date"),
    ("bumps[]",                 None),
    ("wardrobe_ref",            None),
    ("mileage",                 None),
    ("agreement",               None),
    ("rate_basis",              None),
    ("consent_scope",           None),
    ("would_have_hired_count",  "volunteer_requirement_vreq.vreq_MinCount / vreq_MaxCount"),
]

def rule(t):
    print("\n" + "=" * 78); print(t); print("=" * 78)

def main():
    if os.path.exists(DB): os.remove(DB)
    cx = sqlite3.connect(DB)
    cx.executescript(open(os.path.join(HERE, "schema_sqlite.sql")).read())
    cx.execute("PRAGMA foreign_keys=ON")

    rule("STEP 1 — the real schema loads, and foreign keys are ON")
    tabs = [r[0] for r in cx.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    print(f"tables created from ChurchCRM's real Install.sql: {len(tabs)}")
    for t in tabs: print(f"  {t}")
    print("\nforeign_keys pragma =", cx.execute("PRAGMA foreign_keys").fetchone()[0])

    rule("STEP 2 — insert a REAL background-artistry engagement, existing tables only")
    # A production is a ministry; a shooting day is an event; the crowd tier is a
    # position; the day is an occurrence; the booking is an assignment.
    cx.executescript("""
    INSERT INTO volunteer_ministry_vmin (vmin_ID, vmin_Name, vmin_Active, vmin_CreatedDate)
      VALUES (1, 'Production: EXAMPLE FEATURE', 1, '2026-12-01 09:00:00');
    INSERT INTO volunteer_team_vtem (vtem_ID, vtem_vmin_ID, vtem_Name, vtem_Active)
      VALUES (1, 1, 'Background / Atmosphere', 1);
    INSERT INTO volunteer_position_vpos
      (vpos_ID, vpos_vmin_ID, vpos_vtem_ID, vpos_Name, vpos_Active, vpos_Recruiting)
      VALUES (1, 1, 1, 'General Background', 1, 1);
    INSERT INTO events_event (event_id, event_title, event_start, event_end, event_ministry_id)
      VALUES (1, 'Day 14 - town square crowd', '2026-12-25 06:30:00', '2026-12-25 18:30:00', 1);
    INSERT INTO volunteer_schedule_vsch
      (vsch_ID, vsch_vmin_ID, vsch_vtem_ID, vsch_Name, vsch_LinkMode, vsch_WindowStart, vsch_Active)
      VALUES (1, 1, 1, 'Principal photography', 'event_type', '2026-12-01', 1);
    INSERT INTO volunteer_occurrence_vocc
      (vocc_ID, vocc_vsch_ID, vocc_event_id, vocc_OccurrenceDate, vocc_Status, vocc_GeneratedDate)
      VALUES (1, 1, 1, '2026-12-25', 'scheduled', '2026-12-01 09:00:00');
    INSERT INTO volunteer_requirement_vreq
      (vreq_ID, vreq_vocc_ID, vreq_vpos_ID, vreq_MinCount, vreq_MaxCount)
      VALUES (1, 1, 1, 120, 150);
    INSERT INTO person_per (per_ID, per_FirstName, per_LastName, per_DateEntered)
      VALUES (1, 'A.', 'Performer', '2026-11-30 10:00:00');
    INSERT INTO volunteer_assignment_vasg
      (vasg_ID, vasg_vocc_ID, vasg_vpos_ID, vasg_per_ID, vasg_Status, vasg_Source, vasg_AssignedDate)
      VALUES (1, 1, 1, 1, 'accepted', 'coordinator', '2026-12-18 11:00:00');
    INSERT INTO volunteer_response_vrsp
      (vrsp_ID, vrsp_vasg_ID, vrsp_per_ID, vrsp_Response, vrsp_ResponseDate, vrsp_Channel)
      VALUES (1, 1, 1, 'accepted', '2026-12-18 15:42:00', 'web');
    INSERT INTO event_attend (attend_id, event_id, person_id, checkin_date, checkout_date)
      VALUES (1, 1, 1, '2026-12-25 06:28:00', '2026-12-25 19:05:00');
    """)
    cx.commit()
    print("inserted: ministry, team, position, event, schedule, occurrence,")
    print("          requirement, person, assignment, response, attendance")
    print("rows:", {t: cx.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                    for t in ("volunteer_assignment_vasg", "volunteer_response_vrsp",
                              "event_attend", "volunteer_requirement_vreq")})

    rule("STEP 3 — the booking half of the voucher, queried from existing tables")
    q = """
    SELECT p.per_FirstName || ' ' || p.per_LastName      AS person_ref,
           e.event_title                                  AS production_ref,
           o.vocc_OccurrenceDate                          AS shoot_date,
           a.checkin_date                                 AS call_time,
           a.checkout_date                                AS wrap_time,
           r.vreq_MinCount || '-' || r.vreq_MaxCount      AS would_have_hired_count,
           g.vasg_Status                                  AS booking_status,
           g.vasg_Source                                  AS booking_source,
           s.vrsp_ResponseDate                            AS consent_timestamp_proxy,
           s.vrsp_Channel                                 AS consent_channel_proxy
      FROM volunteer_assignment_vasg g
      JOIN person_per p                ON p.per_ID = g.vasg_per_ID
      JOIN volunteer_occurrence_vocc o ON o.vocc_ID = g.vasg_vocc_ID
      JOIN events_event e              ON e.event_id = o.vocc_event_id
      JOIN volunteer_requirement_vreq r ON r.vreq_vocc_ID = o.vocc_ID
                                      AND r.vreq_vpos_ID = g.vasg_vpos_ID
      LEFT JOIN event_attend a         ON a.event_id = e.event_id AND a.person_id = p.per_ID
      LEFT JOIN volunteer_response_vrsp s ON s.vrsp_vasg_ID = g.vasg_ID
    """
    cur = cx.execute(q); cols = [d[0] for d in cur.description]
    for row in cur.fetchall():
        for c, v in zip(cols, row): print(f"  {c:26} = {v}")
    print("\n=> the booking lifecycle, the headcount and the call/wrap times come out")
    print("   of the EXISTING schema with no modification whatsoever.")

    rule("STEP 4 — the twelve fields, scored against the real schema")
    have = [f for f, m in FIELDS if m]; lack = [f for f, m in FIELDS if not m]
    for f, m in FIELDS:
        print(f"  {'OK  ' if m else 'GAP '} {f:24} {m or '-- nowhere in 87 tables --'}")
    print(f"\n  land on existing structure : {len(have)}/12")
    print(f"  have no home               : {len(lack)}/12  -> {', '.join(lack)}")

    rule("STEP 5 — `141-P1` under test: can the gaps be closed WITHOUT A NEW TABLE?")
    print(textwrap.dedent("""\
        ChurchCRM's custom-field mechanism is the candidate, and it is real:
        src/ChurchCRM/Service/CustomFieldService.php:695 executes

            ALTER TABLE `$table` ADD `$column` $columnType DEFAULT NULL

        So a 'custom field' in ChurchCRM is a COLUMN on person_custom, created by
        DDL at runtime. person_custom itself ships with ONE column (per_ID) and no
        value columns at all -- confirmed in the loaded schema below."""))
    print("  person_custom columns as shipped:",
          [r[1] for r in cx.execute("PRAGMA table_info(person_custom)")])
    print(textwrap.dedent("""
        That mechanism can carry a SCALAR. Eleven of the twelve fields are scalars.
        `bumps[]` is NOT: a background day carries zero-or-more bumps (wet work,
        wardrobe change, own car, smoke, haircut), each with its own rate line.
        A repeating group cannot be a column without either
          (a) denormalising to bump_1..bump_N -- which fixes N and loses the rate
              line, or
          (b) packing JSON into one column -- which makes the rate line unqueryable,
              and the rate line is the thing a payroll auditor checks.
        Both defeat the purpose of the artefact, which is EVIDENCE."""))
    try:
        cx.execute("ALTER TABLE person_custom ADD COLUMN c1 TEXT DEFAULT NULL")
        print("\n  ran the real custom-field DDL path against the live database: OK")
        print("  person_custom columns after one custom field:",
              [r[1] for r in cx.execute("PRAGMA table_info(person_custom)")])
        print("  => a custom field is a COLUMN. No new TABLE was needed for a scalar.")
    except Exception as ex:
        print("  custom-field DDL failed:", ex)

    rule("STEP 6 — the minimal honest DDL, applied and exercised")
    cx.executescript("""
    -- scalars: the custom-field path would do, but on the ENGAGEMENT not the PERSON,
    -- because a rate basis and a consent scope are facts about ONE DAY, not a person.
    ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_Agreement      TEXT;
    ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_RateBasis      TEXT;
    ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_RateEffective  TEXT;
    ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_ConsentScope   TEXT;
    ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_WardrobeRef    TEXT;
    ALTER TABLE volunteer_assignment_vasg ADD COLUMN vasg_MileageKm      REAL;
    -- the repeating group: this is the new TABLE that `141-P1` said would not be needed
    CREATE TABLE voucher_bump_vbmp (
      vbmp_ID        INTEGER PRIMARY KEY,
      vbmp_vasg_ID   INTEGER NOT NULL,
      vbmp_Kind      TEXT NOT NULL CHECK (vbmp_Kind IN
                       ('wet_work','wardrobe_change','own_car','smoke','haircut','night','meal_penalty')),
      vbmp_RateBasis TEXT NOT NULL,
      vbmp_Qty       REAL NOT NULL DEFAULT 1,
      vbmp_Notes     TEXT,
      CONSTRAINT fk_vbmp_assignment FOREIGN KEY (vbmp_vasg_ID)
        REFERENCES volunteer_assignment_vasg (vasg_ID) ON DELETE CASCADE
    );
    UPDATE volunteer_assignment_vasg SET
      vasg_Agreement     = 'SAG-AFTRA 2026 TV/Theatrical, Schedule X (general background)',
      vasg_RateBasis     = 'schedule_x.general_background.day',
      vasg_RateEffective = '2026-07-01',
      vasg_ConsentScope  = 'replica:none; stills:promo_only',
      vasg_WardrobeRef   = 'WR-0142',
      vasg_MileageKm     = 38.4
      WHERE vasg_ID = 1;
    INSERT INTO voucher_bump_vbmp (vbmp_vasg_ID, vbmp_Kind, vbmp_RateBasis, vbmp_Qty)
      VALUES (1, 'wet_work',        'schedule_x.bump.wet_work',  1),
             (1, 'own_car',         'schedule_x.bump.own_car',   1),
             (1, 'wardrobe_change', 'schedule_x.bump.wardrobe',  2);
    """)
    cx.commit()
    print("applied: 6 ALTER TABLE ... ADD COLUMN (scalars, on the engagement)")
    print("applied: 1 CREATE TABLE voucher_bump_vbmp (the repeating group)")
    print("\nforeign key enforcement is real -- inserting a bump against a")
    print("non-existent engagement must fail:")
    try:
        cx.execute("INSERT INTO voucher_bump_vbmp (vbmp_vasg_ID, vbmp_Kind, vbmp_RateBasis)"
                   " VALUES (9999, 'smoke', 'x')")
        print("  !! FK NOT enforced -- the test is void")
    except sqlite3.IntegrityError as ex:
        print(f"  rejected as expected: {ex}")
    print("\nand the bump domain is a real CHECK constraint:")
    try:
        cx.execute("INSERT INTO voucher_bump_vbmp (vbmp_vasg_ID, vbmp_Kind, vbmp_RateBasis)"
                   " VALUES (1, 'not_a_bump', 'x')")
        print("  !! CHECK NOT enforced")
    except sqlite3.IntegrityError as ex:
        print(f"  rejected as expected: {ex}")

    rule("STEP 7 — the voucher of record, produced as evidence")
    cur = cx.execute("""
      SELECT p.per_FirstName || ' ' || p.per_LastName AS person_ref,
             e.event_title                            AS production_ref,
             o.vocc_OccurrenceDate                    AS shoot_date,
             a.checkin_date                           AS call_time,
             a.checkout_date                          AS wrap_time,
             g.vasg_Agreement                         AS agreement,
             g.vasg_RateBasis || ' @ ' || g.vasg_RateEffective AS rate_basis,
             g.vasg_ConsentScope                      AS consent_scope,
             g.vasg_WardrobeRef                       AS wardrobe_ref,
             g.vasg_MileageKm                         AS mileage_km,
             r.vreq_MinCount                          AS would_have_hired_count,
             (SELECT GROUP_CONCAT(vbmp_Kind || ' x' || CAST(vbmp_Qty AS INT), '; ')
                FROM voucher_bump_vbmp WHERE vbmp_vasg_ID = g.vasg_ID) AS bumps,
             s.vrsp_ResponseDate || ' (' || s.vrsp_Channel || ')' AS accepted_at
        FROM volunteer_assignment_vasg g
        JOIN person_per p                 ON p.per_ID = g.vasg_per_ID
        JOIN volunteer_occurrence_vocc o  ON o.vocc_ID = g.vasg_vocc_ID
        JOIN events_event e               ON e.event_id = o.vocc_event_id
        JOIN volunteer_requirement_vreq r ON r.vreq_vocc_ID = o.vocc_ID
                                         AND r.vreq_vpos_ID = g.vasg_vpos_ID
        LEFT JOIN event_attend a          ON a.event_id = e.event_id AND a.person_id = p.per_ID
        LEFT JOIN volunteer_response_vrsp s ON s.vrsp_vasg_ID = g.vasg_ID
    """)
    cols = [d[0] for d in cur.description]
    for row in cur.fetchall():
        print("  " + "-" * 74)
        for c, v in zip(cols, row): print(f"  {c:24} = {v}")
    print("  " + "-" * 74)
    print("\nNOTE: no money. Not one currency amount is stored anywhere above --")
    print("only a rate BASIS and an effective DATE, which is `Pattern 392` step 5's")
    print("own requirement and the reason the artefact survives a rate change.")

    rule("VERDICT")
    print(f"  141-P1 (no new TABLE)      : REFUTED -- 1 new table was unavoidable")
    print(f"                               (`bumps[]` is a repeating group)")
    print(f"  fields on existing schema  : {len(have)}/12")
    print(f"  closed by ADD COLUMN       : 6/12")
    print(f"  required a new TABLE       : 1/12 (bumps[])")
    print(f"  total DDL to ship a voucher: 6 columns + 1 table, on an MIT base")
    cx.close()
    print(f"\n  database written to: {DB}")

if __name__ == "__main__":
    main()
