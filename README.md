# Certified bounds on optimal selfish-mining revenue (SSZ model, γ = 0, α = 0.45)

**Author:** lordmaster (mithril-logic)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24577285.svg)](https://doi.org/10.5281/zenodo.24577285)

Version DOI: [10.5281/zenodo.24577285](https://doi.org/10.5281/zenodo.24577285) (this archival release, v1.0.1).
Concept DOI: [10.5281/zenodo.24577284](https://doi.org/10.5281/zenodo.24577284) (always resolves to the latest version).

## Result

In the Bitcoin selfish-mining model of Sapirshtein, Sompolinsky and Zohar (SSZ), "Optimal Selfish Mining
Strategies in Bitcoin" (extended version arXiv:1507.06183v2; FC 2016 conference version), with γ = 0 and attacker
share α = 9/20:

> **sup REV < 0.67005787**, exactly certified.
> For comparison, the upper bound in Table 2 of arXiv:1507.06183v2 (T = 95) is **0.70109**. The conference version
> (T = 75) lists 0.72203. In the sources we checked we found no earlier certified upper bound below 0.70109 for this
> cell; this is a statement about the sources searched, not a proof of priority.

The bound comes from an exact-rational average-reward dual certificate for SSZ's over-paying MDP N_ρ^T at
truncation T = 2000 and ρ = 67005787/10^8. Every one of the 32,010,003 (state, action) inequalities is checked in
integer/`Fraction` arithmetic. The exact maximum residual is the gain g = −29177/5497558138880 ≈ −5.307×10⁻⁹ < 0.
This uses the sign implication of SSZ's Proposition 3 at γ = 0, with the truncation compensation corrected as
described below, for SSZ's revenue REV = E[liminf X_n/(X_n+Y_n)] (their eq. (1)). The proof assumes, for the stationary
regenerative policies it covers: finite positive mean epoch length, integrable epoch rewards, and a positive expected
number of accepted blocks per epoch. The paper (`main.pdf`, in preparation) states these and the other assumptions used.

**Enclosure.** An explicit stationary policy (adopt at the boundary T = 1500, so its rewards equal those of the
untruncated model) has an exact policy-inequality certificate: min over all states of
r + ΣP·h − h = 837/1374389534720 > 0 at ρ = 67005786/10^8. Its long-run revenue is therefore REV > 0.67005786.
This is an exact inequality certificate, not an exact rational computation of the policy's REV. So

    0.67005786 < sup REV < 0.67005787     (α = 0.45, γ = 0; width 1e-8)

For comparison, Table 2 of arXiv:1507.06183v2 gives the interval [0.66891, 0.70109] (ε-optimal policy revenue and
computed upper bound). Bar-Zur, Eyal and Tamar (arXiv:2007.05614) report a policy revenue of 0.66894 at fork length 95.

## Two errata in SSZ's proof appendix

Both errata concern the derivation of the truncation compensation of N_ρ^T, that is, eq. (7) and the display after
it (eq. (28)), with equation numbers as in arXiv:1507.06183v2. The change is not one-directional: on the boundary
a = T ≥ h the corrected reward is larger by exactly (1−ρ)K, but on the boundary h = T > a it is smaller at some states
and larger at others (see ERRATA.md). We therefore do not say the printed reward "under-pays"; what the errors affect is
the proof of Proposition 3, which is not established for the printed N_ρ^T. Full derivations are in
[ERRATA.md](ERRATA.md).

- **E1, Lemma 13 / eq. (22) (and so eqs. (26), (27), (7)).** From the origin, the gap walk D = a − h returns to 0
  with probability α + (1−α)·α/(1−α) = **2α**, not α/(1−α). The +1 side, which returns almost surely, was omitted.
  The expected number of returns is therefore 2α/(1−2α), and
  E[last(a,h)] = 2K + ((a−h)/(1−2α) + a + h)/2 with K = α(1−α)/(1−2α)². The printed formula has K in place of 2K.
- **E2, proof of Prop. 3 / eq. (28).** For T = h > a and d = h − a, the paper uses
  E[a₀ | return] = d/(1−2α). That expression is the expected *duration* of the excursion. The position is
  E[a₀ | return] = **h + α d/(1−2α)**, since a₀ ≥ h always.

Checks at α = 0.45: an exact series gives E[last(0,0)] = 49.5 (printed formula: 24.75; corrected: 49.5). The
identity behind E2 holds exactly in rational arithmetic for d ≤ 60. See `logs/verify_compensation.txt`
(that log also contains a Monte Carlo sanity run, which we do not use as evidence because it reports no uncertainty)
and `logs/compensation_difference.txt` (exact difference between corrected and printed rewards).

The headline certificate is valid both for N_ρ^T **as printed** and for the **corrected** N_ρ^T. The maximum residual
occurs at an interior state, (a,h) = (1648,1661), so neither compensation is binding. Soundness rests on the
corrected version, for which Part I of SSZ's argument was re-derived.

## Verify (Python 3, standard library only)

```sh
git clone https://github.com/mithril-logic/selfish-mining-bounds && cd selfish-mining-bounds
sh verify/fetch_release_assets.sh       # downloads the two large certificates from release v1.0
sh verify/run_checks.sh                 # last line: PASS   (about 30 s, < 200 MB RAM)
```

`run_checks.sh` checks every file against `SHA256SUMS` and runs the exact checker
(`verify/check_cert.py`, which rebuilds N_ρ^T from the paper's Table 1 and Sec. 4.2 on its own). It checks:

- the T = 2000 headline certificate, under both compensations;
- the T = 1000 and T = 250 supporting certificates;
- the T = 1500 lower policy certificate (`verify/check_policy.py`);
- the negative controls, each of which must be rejected;
- the exact E2 identity.

Recorded output is in `logs/verify_output.txt`.

### Large files (GitHub release v1.0 assets, not in git)

All digests below are SHA-256 of the **compressed `.gz` files** as released.

| file | bytes | sha256 (compressed file) |
|---|---|---|
| `upper_a45_T2000_rho67005787.txt.gz` (headline upper certificate) | 31448389 | `1c95c8f035bc8fb8f68e5a86fb8bf9fc3db6b6eed8383881ca63db959aec2f0f` |
| `lower_a45_T1500_rho67005786.txt.gz` (lower policy certificate; policy file `certs/lower_a45_T1500_rho67005786.pol.gz` is in git) | 9366585 | `5b5820431787688b6cf011777cff96572190ec6fc7accacb42ec3d90f72b4592` |

The gzip bytes include a timestamp. `build/DECOMPRESSED_SHA256` lists hashes of the decompressed text, which a
rebuild reproduces bit for bit. A fresh rebuild of the headline certificate gave decompressed sha256
`1d816e71…c59f3`, identical to the released file (`logs/regen_T2000.txt`).

## Rebuild (numpy)

`build/ssp.py` is a float Gauss–Seidel solver for the label-collapsed stochastic-shortest-path form of N_ρ^T (or
M_ρ^T). At γ = 0 the fork label does not change any transition or reward. `build/mkcert.py` rounds the bias to
integers / 2^40 and writes the certificate. `build/roots.py` bisects for the root ρ* of the optimal gain.

```sh
sh build/regenerate.sh regen small     # T = 250 / 1000 certificates and small controls (~1 min)
sh build/regenerate.sh regen all       # also the T = 2000 headline and T = 1500 lower certificates
```

The builder is untrusted. Only the exact checkers in `verify/` matter for the result.
`sh build/exact_brackets.sh T LO HI` re-creates the exact root brackets used in the paper's Table 2 (logs in `logs/bracket_exact/`).

Certificate format: a gzip text file. Line 1 is a JSON header (alpha, rho, T, scale_log2 = 40). It is followed by
T+1 lines; line a holds the integers H[a][0..T], and the bias is h(a,h,f) = H[a][h]/2^40 for every fork label f.
Policy files have T+1 lines of T+1 characters (`a` adopt, `w` wait, `o` override).

## What is NOT claimed

- Nothing for γ > 0, and no α other than 0.45.
- Nothing beyond SSZ's framework. The conclusion uses SSZ's Proposition 3 with corrected compensation. Part I was
  re-derived with the corrected formulas. Part II (the ratio argument), Lemma 8 and SSZ's policy-class and
  admissibility assumptions are used as stated in SSZ, not re-proved.
- Not an exact value of the optimum. The lower side is an inequality certificate for one policy.
- Not a claim that SSZ's published Table 2 numbers are wrong. They were computed with the printed compensation. In
  our float computation the corrected-N root at T = 95 is ≈ 0.680871, which is below 0.70109 (uncertified). Note that
  the root of the over-paying gain is not what SSZ's Algorithm 1 outputs (it returns ρ' + 2(u + ε')), and we did not
  re-run Algorithm 1.
- Not a new method. This is SSZ's own over-paying-MDP approach, run at a much larger T, with corrected compensation
  and exact rational certification.

## Future work

Analogous certificates for α = 0.475 exist but are held for a later release; they are not part of this repository.

## Independent verification

All checks listed here were done by AI sessions. No human referee has checked the result yet.

- **Independent implementation (reproduction session).** A separate AI session wrote its own builder, exact checker and
  errata scripts from the paper before reading this code. It obtained the same exact residual for the headline
  certificate, both by a label-collapsed check and by a full labelled enumeration of all 32,010,003 pairs, and
  reproduced the lower certificate, the negative controls and the calibration. It re-derived both errata.
- **Independent implementation (criterion session).** A second separate AI session wrote an independent exact checker
  with three compensation variants, including both readings of the (T,T) state, and obtained the same residual for
  all of them. It re-derived both errata and re-proved Part I of Prop. 3 with the corrected compensation. (It
  checked the lower certificate with this repository's code only.)
- **Literature review.** A third separate AI session searched the arXiv and conference versions of SSZ, the follow-up
  literature (including arXiv:2007.05614 and arXiv:2607.24415), citing papers and the published SSZ implementation. It
  found no earlier upper bound below 0.70099 for this cell and no prior report of either erratum. It did not reproduce
  certificates.
- **External review.** An outside AI review of the draft note generated its own bias arrays with a C++ program and
  checked them with its own Python program, independently reproducing the α = 0.45 inequalities (upper certificates under
  both compensation formulas, and the lower policy certificate). It also found an error in an earlier version of the
  floating-point root table (printed-compensation roots had been listed in the corrected column at T = 1000 and
  T = 1500); the corrected table and its exact brackets are in `logs/bracket_exact/` and `logs/roots_rerun/`
  (see `logs/README.md`).

## Citation

```bibtex
@misc{selfish_mining_bounds_2026,
  author       = {{lordmaster}},
  title        = {Certified bounds on optimal selfish-mining revenue in the {SSZ} model, and two errata},
  year         = {2026},
  howpublished = {\url{https://github.com/mithril-logic/selfish-mining-bounds}},
  note         = {GitHub: mithril-logic. Release v1.0.1},
  doi          = {10.5281/zenodo.24577285}
}
@misc{ssz2016,
  author    = {Ayelet Sapirshtein and Yonatan Sompolinsky and Aviv Zohar},
  title     = {Optimal Selfish Mining Strategies in {B}itcoin},
  year      = {2015},
  note      = {arXiv:1507.06183v2 (extended version); FC 2016 conference version, LNCS 9603}
}
```

See also `CITATION.cff`.

## License

Code (`verify/`, `build/`, scripts): MIT, see `LICENSE`. Text, certificates and data (`*.md`, `certs/`, release
assets, `logs/`): CC BY 4.0, see `LICENSE-CC-BY-4.0.txt`.
