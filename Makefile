# media-kb — pass 170. `make hooks` is the installer 167-R11 needed a third term for.
.PHONY: hooks gate gate-asym asof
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
