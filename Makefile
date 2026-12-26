# media-kb — pass 172. `make hooks` is the installer 167-R11 needed a third term for.
.PHONY: hooks gate gate-asym asof scope
hooks:
	@bash scripts/install-hooks.sh
gate:
	@python3 -I compose/code/p166-licence-time/repo_gate.py .
	@python3 -I compose/code/p170-symmetric-grant/oracle_gate4.py .
# 170-P2: the honest price of 169-R3's withholding is the count WITH minus the count WITHOUT.
gate-asym:
	@python3 -I compose/code/p170-symmetric-grant/oracle_gate4.py . --asym
	@python3 -I compose/code/p170-symmetric-grant/oracle_gate4.py . --no-withhold
asof:
	@python3 -I compose/code/p171-as-of/asof_audit.py .
# 172-R1/172-R6: the as-of question asked with SECTION bounds and a CREATION oracle.
# `make asof` uses git blame, which dates a line's last EDIT -- so it charges a repaired row as a
# late insertion. This target re-tests every in-section accusation with `git log --reverse -S<slug>`
# and separately reports the OVERREACH span, which is where 100 % of the 171 figure actually lives.
scope:
	@python3 -I compose/code/p172-unterminated-claim/scope_audit.py .
