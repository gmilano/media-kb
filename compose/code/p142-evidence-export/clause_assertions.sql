-- `Pattern 400`'s three bargained duties, expressed as assertions over the
-- pass-141 ChurchCRM-derived schema PLUS the single column `vasg_ScanNoticeAt`.
-- Each block returns exactly two columns: verdict ('PASS'/'FAIL') and a detail
-- string. Blocks are separated by the -- @@DUTY@@ marker and the first line of
-- each block is its name. Run by export_evidence.py step 2.

-- @@DUTY@@
-- D1 — 48-hour scan notice: a body scan may not be called with less than 48h notice
SELECT
  CASE WHEN julianday(o.vocc_OccurrenceDate) - julianday(g.vasg_ScanNoticeAt) >= 2.0
       THEN 'PASS' ELSE 'FAIL' END,
  'notice ' || g.vasg_ScanNoticeAt || ' -> scan day ' || o.vocc_OccurrenceDate ||
  ' = ' || printf('%.1f',
      (julianday(o.vocc_OccurrenceDate) - julianday(g.vasg_ScanNoticeAt)) * 24.0) ||
  ' h (duty: >= 48.0 h)'
FROM volunteer_assignment_vasg g
JOIN volunteer_occurrence_vocc o ON o.vocc_ID = g.vasg_vocc_ID
WHERE g.vasg_ID = 1;

-- @@DUTY@@
-- D2 — consent scope: must name the replica disposition specifically, not generally
SELECT
  CASE WHEN g.vasg_ConsentScope IS NOT NULL
        AND TRIM(g.vasg_ConsentScope) <> ''
        AND g.vasg_ConsentScope LIKE '%replica:%'
        AND g.vasg_ConsentScope NOT LIKE '%replica:all%'
       THEN 'PASS' ELSE 'FAIL' END,
  'consent_scope = ' || COALESCE(g.vasg_ConsentScope, '(null)') ||
  ' | names a replica disposition: ' ||
  CASE WHEN g.vasg_ConsentScope LIKE '%replica:%' THEN 'yes' ELSE 'NO' END
FROM volunteer_assignment_vasg g
WHERE g.vasg_ID = 1;

-- @@DUTY@@
-- D3 — a replica may not be used to avoid the bargained coverage numbers
-- 🔴 v1 of this assertion asserted (engaged + replicated) <= vreq_MinCount and
-- returned PASS for a row with 1 engagement against a minimum of 120. That is the
-- WRONG DIRECTION: it rewards under-hiring. v2 asserts what the clause actually
-- says -- if ANY replica use is booked on this occurrence, the number of HUMAN
-- engagements must still reach the bargained minimum -- and distinguishes
-- NOT-ENGAGED (no replica booked) from PASS, because a duty that never fired is
-- not a duty that was met.
SELECT
  CASE
    WHEN r.vreq_MinCount IS NULL THEN 'FAIL'
    WHEN (SELECT COUNT(*) FROM volunteer_assignment_vasg z
          WHERE z.vasg_vocc_ID = g.vasg_vocc_ID
            AND z.vasg_ConsentScope LIKE '%replica:all%') = 0
      THEN 'NOT-ENGAGED'
    WHEN (SELECT COUNT(*) FROM volunteer_assignment_vasg x
          WHERE x.vasg_vocc_ID = g.vasg_vocc_ID
            AND x.vasg_Status IN ('accepted','completed')
            AND COALESCE(x.vasg_ConsentScope, '') NOT LIKE '%replica:all%')
         >= r.vreq_MinCount
      THEN 'PASS'
    ELSE 'FAIL'
  END,
  'replica-booked rows ' ||
  (SELECT COUNT(*) FROM volunteer_assignment_vasg z
   WHERE z.vasg_vocc_ID = g.vasg_vocc_ID
     AND z.vasg_ConsentScope LIKE '%replica:all%') ||
  ' | human engagements ' ||
  (SELECT COUNT(*) FROM volunteer_assignment_vasg x
   WHERE x.vasg_vocc_ID = g.vasg_vocc_ID
     AND x.vasg_Status IN ('accepted','completed')
     AND COALESCE(x.vasg_ConsentScope, '') NOT LIKE '%replica:all%') ||
  ' | bargained minimum ' || COALESCE(r.vreq_MinCount, -1)
FROM volunteer_assignment_vasg g
JOIN volunteer_occurrence_vocc o      ON o.vocc_ID = g.vasg_vocc_ID
LEFT JOIN volunteer_requirement_vreq r ON r.vreq_vocc_ID = o.vocc_ID
                                      AND r.vreq_vpos_ID = g.vasg_vpos_ID
WHERE g.vasg_ID = 1;
