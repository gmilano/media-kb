"""
korea_stability.py — does a reporting duty's field set stabilise over time?

    python3 -I korea_stability.py /path/to/extracted-korea-dir

NOMINATION 2 FOR PASS 158, taken as written. Korea's Network Act art. 64-5 /
Telecommunications Business Act art. 22-5 transparency duty has run since 2020, which is longer
than the DSA and the 情プラ法 combined. If a duty's indicator set converges, a generator can be
cut once; if it churns, the product is a service.

THE MEASUREMENT, and its limit, stated first. What is measured is the set of INDICATOR LABELS
the filer prints — the row and column captions of the statutory form and the field captions of
its §1 general-status block. Figures are deliberately NOT compared: a figure changing is the
duty working. A LABEL changing is the duty's shape moving.

The labels are harvested from the documents' own text, not from a hand-written list, and the
harvest is reported so it can be checked. Two indices are printed:

  RETAINED  |L2022 ∩ L2025| / |L2022|   — how much of the old set survives
  ADDITIVE  drift is additive iff |L2022 \\ L2025| == 0, i.e. nothing was dropped.

A set that grows while dropping nothing is additive drift; a set that swaps labels is
substitutive, and only substitutive drift forces a generator to be re-cut.
"""
import re, sys, os

FILERS = ["naver", "kakao"]
YEARS = ["2022", "2025"]

# The statutory form's own captions. Each is matched as a literal against the extracted text,
# so a label counts as present only if the filer actually printed it.
CANDIDATE_LABELS = [
    # §1 general status
    "정보통신서비스제공자", "대표자", "정보통신 주요서비스", "3개월 일일평균이용자",
    "정보통신서비스 부문 연평균 매출액", "불법촬영물등 유통방지 책임자",
    # §3 statistics — requesters
    "피해자등", "기관·단체", "신고·삭제", "신고접수", "소계",
    # §3 statistics — grounds
    "성적\\s*불법촬영물", "성적\\s*허위영상물", "아동청소년\\s*성착취물", "신고사유",
    # §3 statistics — outcomes
    "삭제·접속차단", "방심위", "심의요청", "각하·해당없", "처리\\s*결과", "비고",
    # §2/§4/§5/§6 section captions
    "유통방지를 위한 일반적인 노력", "유통방지에 관한 절차", "유통방지 책임자",
    "유통방지 교육", "기술적·관리적 조치", "유통방지 계획",
]


def labels_in(text):
    found = set()
    flat = re.sub(r"[ \t]+", " ", text)
    for lab in CANDIDATE_LABELS:
        if re.search(lab, flat):
            found.add(lab.replace("\\s*", " "))
    return found


def main(d):
    sets = {}
    for f in FILERS:
        for y in YEARS:
            p = os.path.join(d, f"{f}-{y}.txt")
            if not os.path.exists(p):
                print(f"MISSING: {p}")
                return 2
            sets[(f, y)] = labels_in(open(p, encoding="utf-8", errors="replace").read())

    print(f"{'filer':8}{'2022':>8}{'2025':>8}{'kept':>8}{'dropped':>9}{'added':>8}"
          f"{'RETAINED':>11}{'ADDITIVE':>10}")
    print("-" * 70)
    overall_kept = overall_old = 0
    for f in FILERS:
        a, b = sets[(f, "2022")], sets[(f, "2025")]
        kept, dropped, added = a & b, a - b, b - a
        overall_kept += len(kept)
        overall_old += len(a)
        print(f"{f:8}{len(a):>8}{len(b):>8}{len(kept):>8}{len(dropped):>9}{len(added):>8}"
              f"{len(kept)/len(a)*100:>10.1f}%{('YES' if not dropped else 'NO'):>10}")
        if dropped:
            print(f"         dropped: {sorted(dropped)}")
        if added:
            print(f"         added:   {sorted(added)}")
    print("-" * 70)
    print(f"{'ALL':8}{overall_old:>8}{'':>8}{overall_kept:>8}"
          f"{'':>9}{'':>8}{overall_kept/overall_old*100:>10.1f}%")
    print()

    # Cross-filer: do two filers of the SAME year print the same set? A duty that has
    # stabilised over time has not necessarily stabilised across filers.
    for y in YEARS:
        n, k = sets[("naver", y)], sets[("kakao", y)]
        inter = n & k
        print(f"{y} cross-filer agreement naver∩kakao: {len(inter)} of "
              f"{len(n | k)} union = {len(inter)/len(n | k)*100:.1f}%")
    print()
    print("HARVEST (naver 2025), so the label set can be checked rather than trusted:")
    for lab in sorted(sets[("naver", "2025")]):
        print("  *", lab)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
