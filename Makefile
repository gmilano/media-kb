# media-kb — pass 173. `make hooks` is the installer 167-R11 needed a third term for.
.PHONY: hooks gate gate-asym asof scope term term-creation novel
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
# 173-R4: the terminator, IN THE CALL PATH rather than in the files. Runs the attribution in FOUR
# modes in one pass -- none / section / marker / both -- so the contribution of the `## ` heading and
# the contribution of `Pattern 502`'s as-of-scope markers are separable. Measured: the heading buys
# 100.0 % of the baseline (3,857 -> 1) and the markers buy 0, on their own and on top of it.
# `make term-creation` adds nomination 2's CREATION oracle (`git log --reverse -S`): zero network
# calls, one `log -S` per distinct file+slug, cached by slug.
term:
	@python3 -I compose/code/p173-redundant-terminator/asof_audit2.py .
term-creation:
	@python3 -I compose/code/p173-redundant-terminator/asof_audit2.py . --creation
# 174-R1: does a NOMINATION ask for what the catalogue already holds? Pass 173's nomination 1 called
# the composite-licence class "ONE REPOSITORY WIDE" while `composite` stood in 7 of 8 content files;
# pass 111 published the class, pass 142 published the rate, and the nomination's bar was pass 142's
# own number. An ADVISOR, not a gate (169-R4) -- and its three automatic designs all FAILED on that
# case, which is measured in its own output. `--token=w[,w...]` is the form that works.
novel:
	@python3 -I compose/code/p174-absent-exemplar/novel.py .
