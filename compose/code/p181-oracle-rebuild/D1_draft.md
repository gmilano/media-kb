# `181-D1` — my own "modified notice" detector fired on the canonical MIT template

The first draft of `mit_predict_v181` declared a notice MODIFIED, and therefore UNSCOREABLE, on:

```python
MODIFIED = re.compile(r"all rights reserved|subject to the following|additional terms|"
                      r"these terms apply|enterprise edition", re.I)
```

`subject to the following conditions` **is a clause of the canonical MIT grant.** Every one of the
169 committed MIT bodies matched it, so the new form returned `scoreable = 0` and the comparison
died on a `ZeroDivisionError` rather than on a number.

**This is `Trend 861` reproducing inside this pass's own new code:** a licence PREDICATE evaluated
over a licence CORPUS counts the TEMPLATE. Pass 179 measured it with `trademark` (28 of 28 GPL-3
bodies, 100.0 %); here the predicate was written by me, one pass after reading that finding.

The ZeroDivisionError is what exposed it. Had one body lacked the clause, the form would have
scored `1 of 1 exact (100.0 %)` and been published as a HIT.
