#!/usr/bin/env python3
"""Pass 135 -- the stem-sum null test, as an EXECUTED instrument (G66-7).

The objective pass/fail pass 134 specified for the foley/sound-post plane: a
print master (PM) must equal the sum of its stems. Sum the stems, invert, add to
the PM; what remains is the residual. A correct turnover nulls to digital
silence. Anything else is a real defect -- a missing stem, a wrong gain, a
flipped polarity, an offset.

This is the KB's OWN implementation (stdlib wave + numpy only). It deliberately
does NOT execute alexeymohr/FinalPass: installing a cloned third-party package
runs its setup code, and that was refused in this environment. The recipe pass
134 specified therefore remains UNEXECUTED and is reported as such; what is
executed here is the pass/fail criterion itself.

Usage: python3 -I stem_null.py PM.wav STEM.wav [STEM.wav ...]
Exit:  0 = nulls (residual <= threshold), 1 = does not null.
"""
import sys
import wave

import numpy as np

THRESHOLD_DBFS = -90.0  # 16-bit noise floor is about -96 dBFS


def read_wav(path):
    with wave.open(path, 'rb') as w:
        if w.getsampwidth() != 2:
            raise SystemExit('%s: only 16-bit PCM supported' % path)
        frames = w.readframes(w.getnframes())
        a = np.frombuffer(frames, dtype='<i2').astype(np.float64) / 32768.0
        if w.getnchannels() > 1:
            a = a.reshape(-1, w.getnchannels()).mean(axis=1)
        return a, w.getframerate()


def dbfs(x):
    if x.size == 0:
        return -np.inf
    r = float(np.sqrt(np.mean(np.square(x))))
    return 20.0 * np.log10(r) if r > 0 else -np.inf


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    pm, sr = read_wav(argv[0])
    total = np.zeros_like(pm)
    for s in argv[1:]:
        a, sr_s = read_wav(s)
        if sr_s != sr:
            raise SystemExit('sample-rate mismatch: %s' % s)
        n = min(len(a), len(total))
        total[:n] += a[:n]
    residual = pm - total
    peak = float(np.max(np.abs(residual))) if residual.size else 0.0
    r_db = dbfs(residual)
    print('  PM            %7.2f dBFS  (%d samples @ %d Hz)' % (dbfs(pm), len(pm), sr))
    print('  stem sum      %7.2f dBFS  (%d stems)' % (dbfs(total), len(argv) - 1))
    print('  RESIDUAL      %7.2f dBFS   peak=%.8f' % (r_db, peak))
    ok = r_db <= THRESHOLD_DBFS
    print('  VERDICT       %s (threshold %.1f dBFS)'
          % ('NULLS -- turnover is complete' if ok
             else 'DOES NOT NULL -- defect present', THRESHOLD_DBFS))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
