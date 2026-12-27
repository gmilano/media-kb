# media-kb — pass 180. `make hooks` is the installer 167-R11 needed a third term for.
.PHONY: hooks gate gate-asym asof scope term term-creation novel coverage sat sat176 accuse \
	cross silence datescope novelhist cross2 read272 datescope2 \
	coverage180 rebuild180 stemaxis family \
	screen misses marker indexaxis oos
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
# 175-P6: `make gate` prints ACCUSATIONS over rows the oracle cannot see. The oracle is the pass-170
# fingerprint and has never been rebuilt, so every row added since is uncovered BY CONSTRUCTION:
# 17.4 % absent for rows older than pass 150, 65.6 % for the last ten passes, 3.78x and monotonic.
# Zero network calls, and NEVER `git blame` (172-R1) -- a slug is dated by the earliest `## ` pass
# section it appears in, the bound `make term` proved buys 100 %.
coverage:
	@python3 -I compose/code/p175-path-bound-grant/gapdist.py
# 175-R4: has the mandated regional research SATURATED? 24 of 27 factual tokens from pass 175's eight
# web searches were already in the eight content files (88.9 %). Run this BEFORE the searches, not
# after: an 80 %+ hit rate means re-point the probe one level down -- article, operator, rate --
# rather than search the instrument again. Pattern 511. Controls are PRINTED (168-R1).
sat:
	@python3 -I compose/code/p175-path-bound-grant/saturation.py
# 176-R2 / Pattern 511 step 2: `make sat` is pinned to pass 175's 27 probes and now returns 100 %
# by construction. `make sat176` runs the generation re-pointed ONE LEVEL DOWN -- article, named
# party, rate -- and prints the 176-R2 warning next to the number, because a substring match against
# a corpus that records its own probes counts the METHODOLOGY as subject matter: 4 of 15 "already
# held" hits were this KB's own prose (`\bEAD\b` matches BEAD). Automatic 15/15, by hand 11/15.
sat176:
	@python3 -I compose/code/p175-path-bound-grant/saturation.py --176
# 176-P1: the accusation step of nomination 1's bill -- the published licence CELL against the file
# this pass read, for the 780 slugs the oracle cannot see. Reads the PROSE, never the census (172-R3).
# Zero network calls; consumes compose/code/p176-uncovered-row/bodies/refingerprint.json.
accuse:
	@python3 -I compose/code/p176-uncovered-row/accuse.py

# 177-R2: the licence-spelling list is a CROSS PRODUCT and pass 176 typed out 31 of its 81 cells.
# Re-probes the 597 "no grant file" slugs at spellings absent from that list. Trunks are reused from
# the committed fingerprint, so no ls-remote is re-spent (147-R3); 175-D4 is armed (a 429 is never a
# 404). Recovered 9 grants, incl. Zulko/moviepy at `LICENCE.txt` -- a spelling published in
# repos/foundations.md:13823 thirty-three passes earlier. Pattern 516 is the generated form.
cross:
	@python3 -I compose/code/p177-unreproducible-denominator/crossprobe.py
# 176's nomination 3: for the slugs with no grant file at any spelling, is this KB's licence CELL a
# claim or a silence? Reads the PROSE, never the census (172-R3). Zero network calls.
silence:
	@python3 -I compose/code/p177-unreproducible-denominator/silence.py
# 176's nomination 4: every citation of 2026-12-02, classified SCOPED / MIS-SCOPED / BARE against
# Trend 843 (the Omnibus delay reaches Art. 50(2) ALONE). 177-D2: "machine-readable marking" IS
# 50(2) -- write the sub-article map before the regex. Zero network calls.
datescope:
	@python3 -I compose/code/p177-unreproducible-denominator/date_audit.py
# 176's nomination 1: `make novel` over the nomination sections of the last 30 passes. 176-R2 is
# closed IN CODE -- the section under test is excluded from its own corpus, and surviving hits are
# classified PRIOR / LATER / OTHERFILE. Loads the wired advisor's own tokenizer so the two cannot
# drift. 18 of 30 flagged; the hand-read says deliberate carry-forward dominates.
novelhist:
	@python3 -I compose/code/p177-unreproducible-denominator/novel_history.py

# pass 178 -- nomination 2 at the FULL generated 85-cell space (Pattern 516), not a hand-typed slice.
# 48 cells remained, not the 42 the nomination priced (81-vs-85 prose/code mismatch, plus 2 of
# pass 176's 31 are not cells of the product). 28,032 probes -> 4 grants, 3 of them LICENCE.rst.
# 178-D4: this script writes its JSON only at the end and a hang at 28,028 lost it; the committed
# crossprobe2_found.json is reconstructed from the bodies listing. WRITE INCREMENTALLY.
cross2:
	@python3 -I compose/code/p178-unread-population/crossprobe2.py
# pass 178 -- nomination 1: reads all 272 rows of the re-derived population (pass 177 said 287 and
# committed no derivation). 10 prohibitions, 9 of the two-grant class. 178-D2: the first run
# defaulted an unknown trunk to "main" (172-R2) and read 143 of 272; HEAD is now resolved per slug.
# 178-D3: MPL matched IMPLIED and ISC matched DISCLAIM -- word-bound every family term.
read272:
	@python3 -I compose/code/p178-unread-population/read272.py
# pass 178 -- nomination 4, with the sub-article map written BEFORE the regex (177-D2). Reports 181
# occurrences / 105 bare where pass 177 published 176 / 101, because pass 177 counted its own corpus
# and then appended +649 lines to it (Pattern 521). Also classifies by REFERENT: 15.5 % of the
# citations are a repository's last-push date, not the Article 50(2) deadline. Zero network.
datescope2:
	@python3 -I compose/code/p178-unread-population/datescope2.py

# pass 180 -- nomination 1, THE REMEDY. `make coverage` read THREE frozen things and the nomination
# named two. Measured: rebuilding the census moves the recent/old ratio by -0.01x; moving the bucket
# window moves it by +1.98x -- and the window was HARDCODED in gapdist.py's own source as
# `pass 165-174 (the last 10)`. This successor takes the census from the WORKING TREE and derives
# every bucket boundary from the newest pass section it can see, so neither can go stale again.
# Zero network, never `git blame` (172-R1). 4,289 -> 4,379 catalogued, 18.3 % -> 20.0 % absent.
coverage180:
	@python3 -I compose/code/p180-frozen-oracle/coverage180.py
# pass 180 -- the rebuild printed BOTH ways, frozen and current, so the movement is attributable.
rebuild180:
	@python3 -I compose/code/p180-frozen-oracle/rebuild.py
# pass 180 -- nomination 3 / 180-P4: the STEM axis audited the way 179-R1 audited the EXTENSION axis.
# 0 grants recovered over 1,071 probes with BOTH controls printed (57 of 63 README reachable, 63/63
# must-miss 404). The axis is CLOSED; 180-R3 says stop re-opening it.
stemaxis:
	@python3 -I compose/code/p180-frozen-oracle/stemaxis.py
# pass 180 -- 180-D6: the family test, by TITLE and corroborated by BYTES. An AGPL-before-GPL list
# misfamilies EVERY GPL-3.0 body, because GPL-3 section 13 is titled "Use with the GNU Affero
# General Public License". Re-run over all 39 bodies: 0 UNKNOWN.
family:
	@python3 -I compose/code/p180-frozen-oracle/family.py

# pass 184 -- 184-P3 / Trend 896. Re-scores pass 182's 120-body older half under FOUR rules and prints
# the identical integer three times: band517.py already counted the holder in BYTES and already carried
# the title delta, so Pattern 544's two named repairs were inside the instrument that retired
# Pattern 517 and the sealed ">= 20 point" lift is 0.0. Zero network; every body already committed.
misses:
	@python3 -I compose/code/p184-roster-axis/misses.py
# pass 184 -- Pattern 547, THE REPAIR THAT PAYS. 42 of the 88 misses sit at delta exactly -13 and their
# first line IS the copyright line: the body has no title, and 'MIT License' + 2 newlines is 13 bytes.
# Pass 181 published the TITLELESS GRANT as its headline and never wired the term into the screen.
# 26.7 % -> 59.2 % on the retirement's own bar. `make oos` scores it out-of-sample on pass 184's bodies.
screen:
	@python3 -I compose/code/p184-roster-axis/screen.py
oos:
	@python3 -I compose/code/p184-roster-axis/screen_oos.py
# pass 184 -- 184-P4. Reads all 170 both-token rows (172-R3: the count is not the evidence) and
# classifies them DUAL / CORRECTION / COMPARISON / AMBIGUOUS. 112 of 170 (65.9 %) are AMBIGUOUS, which
# refutes the sealed ">= 40 of 72" and IS the finding. 184-D2 is closed IN CODE: the first version
# walked every JSON for the word `accus`, matched THIS PASS'S OWN two outputs -- which hold all 72 slugs
# by construction -- and returned 72 of 72. Scoped to prior passes: 4. (176-R2.)
marker:
	@python3 -I compose/code/p184-roster-axis/marker.py
# pass 184 -- Pattern 548, the INDEX axis: the substitute for a roster that is unreachable on three
# channels. GitHub's OWN org index, where every candidate exists by construction. Prints 168-R5
# correctly: nos-nl, ebu-it and RadioTaiwanInternational were returned BY THAT INDEX as organisations
# and then 422 on search/repositories -- the two endpoints disagree, and a 422 is a statement about
# indexable repositories, never about existence. NETWORK: gh api.
indexaxis:
	@python3 -I compose/code/p184-roster-axis/indexaxis.py
