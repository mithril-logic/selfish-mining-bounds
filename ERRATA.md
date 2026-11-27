# Two errata in Sapirshtein, Sompolinsky, Zohar, "Optimal Selfish Mining Strategies in Bitcoin" (arXiv:1507.06183v2)

Equation numbers follow the extended version arXiv:1507.06183v2 (23 Jul 2015); the shorter FC 2016 conference text refers
readers to the extended proof. Throughout: α < 1/2, q = α/(1−α), K = α(1−α)/(1−2α)². In the
oracle argument behind Proposition 3 the attacker only waits, so each new block moves the gap D = a − h by +1
(probability α) or −1 (probability 1−α).

## E1. Lemma 13 / eq. (22): the return probability is 2α (affects eqs. (26), (27), (7))

SSZ write ψ for the last time the walk is in {D ≥ 0}. At that time the walk is on the diagonal, and
last(a,h) = a + (ψ − d)/2 with d = a − h. Here last(a,h) is the attacker's total branch height at time ψ: the
initial height a plus (ψ − d)/2 newly mined blocks. SSZ also give E[ψ₁] = d/(1−2α) for the first hit of the diagonal.
Both statements are correct. Then E[ψ] = E[ψ₁] + E[#returns]·E[excursion length | return].

From the origin, an excursion returns to 0 in one of two ways:
- the first step is +1 (probability α), after which it returns almost surely, because the drift is toward −∞;
- the first step is −1 and the walk comes back (probability (1−α)·q = α).

So P(return) = 2α, and #returns is geometric with mean 2α/(1−2α). SSZ use 1 − α/(1−α) as the probability of no
return, which omits the +1 side, and get α/(1−2α). Given a return, the excursion length has mean 1 + 1/(1−2α) on
either side (correct in SSZ). Hence

    E[ψ]         = d/(1−2α) + 4α(1−α)/(1−2α)²
    E[last(a,h)] = 2K + ( (a−h)/(1−2α) + a + h ) / 2        (SSZ print K instead of 2K)

Corrected eq. (7), for the truncating state T = a ≥ h:  (1−ρ)·( 2K + ((a−h)/(1−2α) + a + h)/2 ).

Check (α = 0.45, `verify/verify_compensation.py`; output in `logs/verify_compensation.txt`). A deterministic
series E[ψ] = Σ_t P(ψ > t) gives:

| (a,h) | E[ψ] | E[last] | printed formula | corrected formula |
|---|---|---|---|---|
| (0,0) | 99.000000 | 49.500000 | 24.75 | 49.5 |
| (5,0) | 149.000000 | 77.000000 | 52.25 | 77.0 |


## E2. Proof of Proposition 3 / eq. (28): E[a₀ | return] = h + αd/(1−2α)

Take the truncating state T = h > a and let d = h − a > 0. The gap returns to 0 with probability q^d (correct in
SSZ). At the return the state is (a₀, a₀) with a₀ = h + U, where U is the number of honest blocks found during the
excursion. The honest chain never shortens before an adopt, so a₀ ≥ h.

Conditioned on a return, the walk is the Doob h-transform: the gap goes down with probability 1−α and up with
probability α. Its duration N satisfies E[N | return] = d/(1−2α), which is exactly the value SSZ print for
E[a₀ | return]. Since U = (N − d)/2, E[U | return] = αd/(1−2α).

Exact check. G(d) = q^d·αd/(1−2α) satisfies the recursion for E[U ; return]:

    G(d) = α G(d−1) + (1−α)(G(d+1) + q^(d+1)),   G(0) = 0,   G(d) → 0

This was verified in rational arithmetic for d = 1..60 at α = 9/20 and α = 19/40. For (a,h) = (249,250) the
corrected value is 254.5 and the printed one is 10.

SSZ bound the post-return reward by (1−ρ)·E[last(a₀,a₀)] "by (22)". With E1 this bound is (1−ρ)(2K + a₀), which
is linear in a₀. The non-return branch (adopt at once, reward −ρh) is correct as printed. Corrected eq. (28), for
T = h > a:

    (1 − q^d)(−ρ h) + q^d (1−ρ) ( 2K + h + α(h−a)/(1−2α) )

Consistency check: at a = h = T both corrected formulas give (1−ρ)(2K + T). The printed formulas disagree there
(K + T versus K).

## Direction of the change (verified in exact arithmetic, `logs/compensation_difference.txt`)

On the boundary a = T ≥ h the corrected reward exceeds the printed one by exactly (1−ρ)K (K = 24.75 at α = 0.45).

On the boundary h = T > a, subtract the two displays and factor out (1−ρ)q^d > 0. The remaining quantity is

    K + h − (1−α)d/(1−2α).

At α = 0.45 and T = 10 it is −20.25 at (a,h) = (0,10) and +29.25 at (9,10). At T = 2000 it is negative for 1632 of
the 2000 states (a,2000), a < 2000, and nonnegative for the other 368. So the corrected reward is smaller than the
printed one at some boundary states and larger at others. A larger oracle bound at a state does not by itself show
that the printed reward under-pays any feasible policy, and we do not claim that.

## Consequence

The two errors change the compensation formulas, and the printed formulas are not the expectations that Part I of
the proof of Prop. 3 requires. So the proof does not establish that the printed N_ρ^T over-pays. With the corrected
(7) and (28), Part I of the proof goes through: pathwise, every override happens at or before ψ, so the attacker's
credited blocks are at most last(a,h); honest penalties are ≤ 0; and the strong Markov property applies at the first
hit of the diagonal. Part II is independent of the formula. The certificates in this repository pass for both the
printed and the corrected N_ρ^T, and soundness rests on the corrected one.

We have not re-run SSZ's Algorithm 1 at T = 95. Algorithm 1 returns ρ' + 2(u + ε'), which is not the root of the
over-paying gain. In our float solver the corrected-N root at T = 95 is ≈ 0.680871, below the published 0.70109. So
the errata do not appear to invalidate SSZ's published numbers.

(PTO, arXiv:2007.05614 §6.2, separately reports an iteration-limit bug in the original OSM code. That is a numerical
issue in an implementation, unrelated to the two analytic errata described here.)
