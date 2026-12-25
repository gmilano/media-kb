# p150 — regression test for the four datable errors pass 149 found in johncrestani1/m3m3tic.
#
# Nomination 2 (`149-G4`) asked for "a patch to someone else's repository with a test attached".
# This is the test. It is written to FAIL against the repository as it stands and to PASS once the
# dates are corrected, which is the only order that proves a test is actually testing something.
#
# Run:  opa test -d policies/_jurisdiction-graph.yaml -d <this file>
#
# Reachability, measured rather than assumed:
#   KR  reachable TWICE  — policy_registry.effective (data) AND the deny message string
#   NG  reachable ONCE   — policy_registry.effective (data)
#   AE  reachable ONCE   — the deny message string (the act-YEAR error, not a date)
#   GB  NOT REACHABLE    — its only copy of the wrong date is a COMMENT. A comment is not data
#                          and cannot be regression-tested. Promote it into the registry first.
package m3m3tic.tests.effective_dates

import rego.v1

registry := data.policy_registry

entry(id) := e if {
	some e in registry
	e.id == id
}

# --- KR: AI Basic Act. Asserted 2026-01-01; the Act took effect 2026-01-22. -------------------
test_kr_ai_basic_act_effective_date if {
	entry("m3m3tic.policy.kr.ai_basic_act_2026").effective == "2026-01-22"
}

# --- NG: ARCON Act 2022. Asserted 2022-05-25, which matches neither assent (2022-06-27) --------
#        nor gazette (2022-07-05).
test_ng_arcon_effective_date if {
	e := entry("m3m3tic.policy.ng.arcon_prevetting").effective
	e != "2022-05-25"
	e in {"2022-06-27", "2022-07-05"}
}

# --- A date that pass 149 checked and found CORRECT, carried as a NEGATIVE control. ------------
# Without it, a registry that failed to load at all would make the two tests above look like
# ordinary failures instead of a broken harness (`149-R3`: a fix not re-tested is worse than
# the defect). This test must PASS both before and after the patch.
test_control_br_cdc_effective_date_is_unchanged if {
	entry("m3m3tic.policy.br.cdc_disclosure").effective == "1990-09-11"
}

# --- A control proving the registry is loaded and non-trivial. ---------------------------------
test_control_registry_loaded if {
	count(registry) > 5
}
