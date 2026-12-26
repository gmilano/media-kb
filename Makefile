# media-kb — pass 169. `make hooks` is the installer 167-R11 needed a third term for.
.PHONY: hooks gate
hooks:
	@bash scripts/install-hooks.sh
gate:
	@python3 -I compose/code/p166-licence-time/repo_gate.py .
	@python3 -I compose/code/p169-unplaced/oracle_gate3.py .
