# Logs

| file / folder | what it is |
|---|---|
| `verify_output.txt` | full output of `sh verify/run_checks.sh` |
| `verify_compensation.txt` | exact identity for erratum E2, deterministic series for E1; the Monte Carlo lines are a sanity run only (no uncertainty reported, not used as evidence) |
| `compensation_difference.txt` | exact corrected-minus-printed truncation reward: always `(1-rho)K` on `a = T >= h`; sign varies with the state on `h = T > a` |
| `truncation_residuals.txt` | maximum residual over truncating states of the T = 2000 headline certificate, printed and corrected |
| `roots_rerun/` | float bisection roots (corrected, printed, under-paying), re-run for the revised Table 2 (alpha = 0.45; tolerance 1e-11) |
| `bracket_exact/` | exact checks behind the exact brackets of Table 2: an upper certificate with g < 0 and a positive-gain policy, both in the corrected over-paying MDP, at the two bracket endpoints (`build/exact_brackets.sh`) |
| `roots_T95.txt`, `regen_*`, `regenerate_small.txt` | earlier T = 95 roots and rebuild checks |

## Correction of Table 2 (corrected-compensation roots at T = 1000 and T = 1500)

An external review pointed out that the draft Table 2 listed `[0.6700578944, 0.6700578944]` (T = 1000) and
`[0.6700578611, 0.6700578612]` (T = 1500) in the *corrected* column, and that the printed-compensation roots are
`0.67005789441886` and `0.67005786117238`. We re-ran all roots here:

| T | corrected (re-run) | printed (re-run) |
|---|---|---|
| 1000 | 0.6700579227 | 0.6700578944 |
| 1500 | 0.6700578613 | 0.6700578612 |

So the draft entry at T = 1000 was indeed the printed-compensation root. How it happened: those two table cells had
been taken from a root log produced by an earlier builder version in which only erratum E2 (eq. (28)) was fixed and
erratum E1 (Lemma 13) was not yet known; that log was marked superseded in the working notes after E1 was found, and
the later log with both errata fixed had the right values (`0.6700579226-7` and `0.6700578612-3`), but the table was
assembled from the superseded file. The other cells (T = 95, 250, 500, 2000 and the under-paying column) agree with the
re-run. The exact brackets in `bracket_exact/` replace the old float brackets, and all certificates are unaffected.
