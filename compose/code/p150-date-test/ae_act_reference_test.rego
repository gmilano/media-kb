# p150 — is the AE error reachable by a test at all?
#
# Pass 149 found AE asserts "Federal Decree-Law No. 34/2023" with effect 2023-01-02. The act is
# No. 34 OF 2021, in force 2022-01-02. Unlike KR and NG, that error is NOT in the jurisdiction
# registry's `effective` field -- the registry's AE date (2022-06-01, influencer licensing) is a
# DIFFERENT and correct date. The wrong act-year survives only inside a deny MESSAGE.
#
# This test proves the message is reachable: it evaluates the real policy with crafted input and
# asserts the emitted message does not cite the wrong act year. It FAILS as the repository stands.
#
# Run:  opa test policies/ /tmp/ae_act_reference_test.rego
package m3m3tic.tests.ae_act_reference

import rego.v1

ae_input := {
	"content": {
		"content_sensitivity_flags": {"religious_disrespect": true},
		"audience": {"geos": ["AE"]},
	},
}

# The deny rule fires -- this control must PASS, otherwise the test below is vacuous.
test_control_ae_policy_fires if {
	count(data.m3m3tic.policy.ae.media_license.deny) > 0 with input as ae_input
}

# No emitted message may cite the act as 34/2023. FAILS before the fix.
test_ae_act_year_not_misstated if {
	every r in data.m3m3tic.policy.ae.media_license.deny {
		not contains(r.message, "34/2023")
	} with input as ae_input
}
