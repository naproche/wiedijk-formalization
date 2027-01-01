# Check of the Wiedijk library with Isabelle2026

**1005 of 1005 files verified, 133,131 goals.** 

Library and theorems: 780 of 780 files verified, 131,149 goals.

Existence and uniqueness for definitions by description (folder definition-check): 225 of 225 files verified, 1,982 goals.

| | |
|---|---|
| Computer | Apple M2 Pro, Mac14,9, 32 GB, macOS 27.3 |
| Isabelle | Isabelle2026, /Applications/Isabelle2026.app/bin/isabelle |
| Naproche | naproche-20260903, `/Applications/Isabelle2026.app/Contents/Resources/contrib/naproche-20260903/arm64-darwin/Naproche`, sha256 `2a8528cbe57a20b1fbb5d93037ff4ea0b76e7066dce2e60c5bb31449c9aa0e48` |
| E | E 3.2.5-ho Puttabong Moondrop (be41955555b56c9616992a99fe1643de343b212c), `/Applications/Isabelle2026.app/Contents/Resources/contrib/e-3.2/arm64-darwin/eprover`, sha256 `b3223adc2a70506da7a885b905fb8c5a13aef1686c6a89158a5dfd06dbaf3708` |
| Vampire | Vampire 4.8 HO - Sledgehammer schedules (2023-10-19), `/Applications/Isabelle2026.app/Contents/Resources/contrib/vampire-4.8-2/arm64-darwin/vampire`, sha256 `2c01c093e34e4c5d035d58b21c17ac209aa17a98baa560d1a95a112ce2174147` |
| Parallel runs | 6 |
| Time | 732 files on 26/27 December 2026, 260 on 28/29 December, 6 on 29 December, 7 on 31 December (see README.md) |
| Sum of all runs | 79 h 18 min |

Verified only in a later run: 3 files.
- `library/number-theory/real-characters` (run 2)
- `library/analysis/cotangent-weights` (run 2)
- `library/graph-theory/euler-inequality` (run 2)

Prover calls that ended without any output (a crash of the prover) and were started again with the same task: 6.

## All files

| File | Result | Goals | Time | Memory (GB) | Runs | Restarted prover calls |
|---|---|---|---|---|---|---|
| library/basis/vocabulary | verified | 0 | 0 s | 0.07 | 1 | 0 |
| library/basis/sets | verified | 14 | 12 s | 0.08 | 1 | 0 |
| library/basis/functions | verified | 7 | 1 s | 0.08 | 1 | 0 |
| library/basis/real-numbers | verified | 204 | 17 s | 0.18 | 1 | 0 |
| library/basis/natural-numbers | verified | 139 | 38 s | 0.31 | 1 | 0 |
| library/basis/finite-sets | verified | 45 | 1 min 25 s | 0.54 | 1 | 0 |
| library/basis/integers | verified | 53 | 4 s | 0.19 | 1 | 0 |
| library/basis/rational-numbers | verified | 23 | 2 s | 0.19 | 1 | 0 |
| library/basis/recursion | verified | 81 | 35 s | 0.57 | 1 | 0 |
| library/basis/sums-and-powers | verified | 246 | 46 s | 0.2 | 1 | 0 |
| library/basis/binomial-coefficients | verified | 110 | 22 s | 0.26 | 1 | 0 |
| library/set-theory/fixed-points | verified | 21 | 5 s | 0.08 | 1 | 0 |
| library/set-theory/equinumerosity | verified | 186 | 51 s | 0.13 | 1 | 0 |
| library/combinatorics/cardinality | verified | 188 | 3 min 35 s | 0.54 | 1 | 0 |
| library/combinatorics/counting-maps | verified | 356 | 5 min 36 s | 0.24 | 1 | 0 |
| library/combinatorics/pair-counting | verified | 117 | 1 min 14 s | 0.32 | 1 | 0 |
| library/combinatorics/two-sets | verified | 31 | 8 s | 0.23 | 1 | 0 |
| library/combinatorics/set-sums | verified | 357 | 3 min 22 s | 0.83 | 1 | 0 |
| library/combinatorics/probability | verified | 203 | 1 min 10 s | 0.23 | 1 | 0 |
| library/combinatorics/square-tilings | verified | 352 | 2 min 11 s | 0.21 | 1 | 0 |
| library/analysis/absolute-value | verified | 202 | 9 s | 0.22 | 1 | 0 |
| library/analysis/powers | verified | 131 | 17 s | 0.21 | 1 | 0 |
| library/analysis/completeness | verified | 56 | 6 s | 0.18 | 1 | 0 |
| library/analysis/completeness-roots | verified | 107 | 30 s | 0.2 | 1 | 0 |
| library/analysis/liouville-constant | verified | 305 | 1 min 14 s | 0.37 | 1 | 0 |
| library/analysis/convergence | verified | 123 | 34 s | 0.25 | 1 | 0 |
| library/analysis/power-estimates | verified | 71 | 8 s | 0.25 | 1 | 0 |
| library/analysis/continuity | verified | 42 | 10 s | 0.22 | 1 | 0 |
| library/analysis/extreme-values | verified | 181 | 57 s | 0.27 | 1 | 0 |
| library/analysis/differentiation | verified | 210 | 1 min 12 s | 0.27 | 1 | 0 |
| library/analysis/derivative-rules | verified | 395 | 3 min 50 s | 0.58 | 1 | 0 |
| library/analysis/cauchy-mean-value | verified | 106 | 1 min 28 s | 0.42 | 1 | 0 |
| library/analysis/approaches | verified | 238 | 56 s | 0.29 | 1 | 0 |
| library/analysis/inside-intervals | verified | 129 | 1 min 52 s | 0.52 | 1 | 0 |
| library/analysis/lhopital-core | verified | 493 | 11 min 43 s | 0.98 | 1 | 0 |
| library/analysis/polynomial-derivatives | verified | 98 | 30 s | 0.49 | 1 | 0 |
| library/analysis/sign-changes | verified | 26 | 14 s | 0.25 | 1 | 0 |
| library/analysis/taylor-remainder | verified | 176 | 1 min 03 s | 0.68 | 1 | 0 |
| library/algebra/groups | verified | 60 | 15 s | 0.1 | 1 | 0 |
| library/algebra/polynomials | verified | 64 | 11 s | 0.24 | 1 | 0 |
| library/algebra/complex-numbers | verified | 174 | 56 s | 0.33 | 1 | 0 |
| library/algebra/four-square-identity | verified | 141 | 1 min 46 s | 0.4 | 1 | 0 |
| library/geometry/plane | verified | 28 | 6 s | 0.23 | 1 | 0 |
| library/analysis/series | verified | 203 | 1 min 09 s | 0.26 | 1 | 0 |
| library/analysis/exponential-series | verified | 467 | 2 min 23 s | 0.4 | 1 | 0 |
| library/analysis/elementary-functions | verified | 320 | 1 min 25 s | 0.71 | 1 | 0 |
| library/analysis/trigonometric-identities | verified | 393 | 4 min 10 s | 0.74 | 1 | 0 |
| library/analysis/roots | verified | 149 | 51 s | 0.38 | 1 | 0 |
| library/analysis/pi | verified | 283 | 1 min 58 s | 0.78 | 1 | 0 |
| library/analysis/arc-functions | verified | 95 | 37 s | 0.83 | 1 | 0 |
| library/analysis/integral | verified | 549 | 14 min 56 s | 0.71 | 1 | 0 |
| library/analysis/chain-rule | verified | 58 | 1 min 54 s | 0.48 | 1 | 0 |
| library/analysis/product-rule | verified | 232 | 4 min 17 s | 0.47 | 1 | 0 |
| library/geometry/angles | verified | 43 | 19 s | 0.78 | 1 | 0 |
| library/geometry/lines | verified | 195 | 2 min 23 s | 0.4 | 1 | 0 |
| library/number-theory/divisibility | verified | 85 | 7 s | 0.15 | 1 | 0 |
| library/number-theory/primes | verified | 16 | 2 s | 0.19 | 1 | 0 |
| library/number-theory/parity | verified | 35 | 16 s | 0.21 | 1 | 0 |
| library/number-theory/cantor-pairing | verified | 181 | 14 s | 0.18 | 1 | 0 |
| library/number-theory/gcd | verified | 41 | 27 s | 0.21 | 1 | 0 |
| library/number-theory/euclids-lemma | verified | 77 | 11 s | 0.23 | 1 | 0 |
| library/number-theory/modular-inverses | verified | 185 | 2 min 19 s | 0.2 | 1 | 0 |
| library/number-theory/paired-products | verified | 115 | 26 s | 0.33 | 1 | 0 |
| library/number-theory/residues | verified | 172 | 53 s | 0.28 | 1 | 0 |
| library/number-theory/units | verified | 101 | 24 s | 0.28 | 1 | 0 |
| library/number-theory/divisor-sums | verified | 465 | 1 min 44 s | 0.35 | 1 | 0 |
| library/number-theory/congruences | verified | 195 | 43 s | 0.32 | 1 | 0 |
| library/number-theory/rearrangement | verified | 200 | 4 min 36 s | 0.33 | 1 | 0 |
| library/number-theory/quadratic-residues | verified | 516 | 13 min 19 s | 0.7 | 1 | 0 |
| library/number-theory/prime-powers | verified | 495 | 2 min 17 s | 1.61 | 1 | 0 |
| library/number-theory/primorial | verified | 600 | 2 min 05 s | 0.66 | 1 | 0 |
| library/algebra/complex-modulus | verified | 347 | 1 min 52 s | 0.84 | 1 | 0 |
| library/algebra/complex-polynomials | verified | 112 | 1 min 15 s | 0.43 | 1 | 0 |
| library/algebra/polynomial-bounds | verified | 253 | 1 min 13 s | 0.67 | 1 | 0 |
| library/analysis/minimum-on-a-square | verified | 74 | 1 min 05 s | 0.24 | 1 | 0 |
| library/basis/class-recursion | verified | 84 | 50 s | 0.17 | 1 | 0 |
| library/algebra/double-sums | verified | 354 | 57 s | 0.33 | 1 | 0 |
| library/algebra/product-agreement | verified | 2 | 2 s | 0.32 | 1 | 0 |
| library/algebra/matrices | verified | 173 | 35 s | 0.35 | 1 | 0 |
| library/algebra/determinants | verified | 213 | 1 min 07 s | 0.49 | 1 | 0 |
| library/algebra/determinant-columns | verified | 505 | 1 min 35 s | 0.69 | 1 | 0 |
| library/algebra/polynomial-identity | verified | 247 | 38 s | 0.45 | 1 | 0 |
| library/algebra/matrix-polynomials | verified | 410 | 2 min 08 s | 0.69 | 1 | 0 |
| library/algebra/determinant-rows | verified | 297 | 54 s | 0.9 | 1 | 0 |
| library/algebra/adjugate | verified | 218 | 1 min 05 s | 0.98 | 1 | 0 |
| library/algebra/subgroups | verified | 32 | 4 s | 0.09 | 1 | 0 |
| library/algebra/translates | verified | 53 | 20 s | 0.1 | 1 | 0 |
| library/algebra/group-actions | verified | 157 | 43 s | 0.14 | 1 | 0 |
| library/algebra/orbit-counting | verified | 200 | 58 s | 0.23 | 1 | 0 |
| library/algebra/translation-action | verified | 96 | 39 s | 0.23 | 1 | 0 |
| library/algebra/conjugates | verified | 127 | 16 s | 0.14 | 1 | 0 |
| library/algebra/coset-space | verified | 82 | 1 min 13 s | 0.28 | 1 | 0 |
| library/algebra/sylow-families | verified | 160 | 1 min 39 s | 0.28 | 1 | 0 |
| library/number-theory/binomial-descent | verified | 108 | 23 s | 0.53 | 1 | 0 |
| library/algebra/three-unknowns | verified | 251 | 1 min 16 s | 1.08 | 1 | 0 |
| library/geometry/triangle-coordinates | verified | 226 | 1 min 35 s | 1.0 | 1 | 0 |
| library/geometry/conics | verified | 171 | 2 min 31 s | 0.84 | 1 | 0 |
| library/algebra/plane-identities | verified | 316 | 1 min 33 s | 0.86 | 1 | 0 |
| library/algebra/feuerbach-identities | verified | 330 | 2 min 14 s | 1.08 | 1 | 0 |
| library/geometry/frames | verified | 113 | 1 min 36 s | 0.79 | 1 | 0 |
| library/geometry/circles | verified | 81 | 32 s | 1.21 | 1 | 0 |
| library/algebra/morley-identities | verified | 325 | 2 min 11 s | 1.2 | 1 | 0 |
| library/analysis/morley-trigonometry | verified | 113 | 1 min 50 s | 1.18 | 1 | 0 |
| library/geometry/sine-rule | verified | 131 | 3 min 28 s | 1.82 | 1 | 0 |
| library/algebra/subfields | verified | 304 | 1 min 19 s | 0.44 | 1 | 0 |
| library/geometry/constructions | verified | 401 | 5 min 30 s | 1.91 | 1 | 0 |
| library/geometry/tarski-axioms | verified | 0 | 0 s | 0.08 | 1 | 0 |
| library/geometry/segment-algebra | verified | 354 | 1 min 17 s | 1.11 | 1 | 0 |
| library/geometry/segments | verified | 63 | 30 s | 0.93 | 1 | 0 |
| library/geometry/segment-pasch | verified | 66 | 57 s | 1.39 | 1 | 0 |
| library/geometry/segment-construction | verified | 55 | 23 s | 1.25 | 1 | 0 |
| library/geometry/segment-rays | verified | 58 | 34 s | 1.19 | 1 | 0 |
| library/geometry/segment-dimension | verified | 69 | 54 s | 1.12 | 1 | 0 |
| library/geometry/segment-continuity | verified | 87 | 55 s | 0.9 | 1 | 0 |
| library/geometry/euclidean-relations | verified | 17 | 13 s | 1.22 | 1 | 0 |
| library/geometry/euclidean-axioms | verified | 56 | 39 s | 0.93 | 1 | 0 |
| library/geometry/tarski-euclidean-model | verified | 35 | 22 s | 1.41 | 1 | 0 |
| library/geometry/klein-algebra | verified | 403 | 4 min 05 s | 1.14 | 1 | 0 |
| library/geometry/klein-points | verified | 103 | 40 s | 1.34 | 1 | 0 |
| library/geometry/klein-weights | verified | 84 | 30 s | 1.42 | 1 | 0 |
| library/geometry/klein-construction | verified | 82 | 53 s | 1.24 | 1 | 0 |
| library/geometry/klein-betweenness | verified | 112 | 1 min 00 s | 1.51 | 1 | 0 |
| library/geometry/klein-dimension | verified | 38 | 41 s | 1.46 | 1 | 0 |
| library/geometry/klein-relations | verified | 15 | 17 s | 1.41 | 1 | 0 |
| library/geometry/klein-axioms | verified | 66 | 32 s | 1.42 | 1 | 0 |
| library/number-theory/integer-multiples | verified | 33 | 6 s | 0.19 | 1 | 0 |
| library/algebra/polynomial-products | verified | 304 | 1 min 41 s | 0.51 | 1 | 0 |
| library/algebra/laplace-values | verified | 369 | 2 min 13 s | 0.54 | 1 | 0 |
| library/analysis/exponential-function | verified | 328 | 2 min 03 s | 0.86 | 1 | 0 |
| library/algebra/hermite-polynomials | verified | 283 | 54 s | 0.58 | 1 | 0 |
| library/number-theory/prime-factorials | verified | 110 | 15 s | 0.25 | 1 | 0 |
| library/analysis/laplace-error | verified | 67 | 48 s | 1.23 | 1 | 0 |
| library/analysis/wallis-integrals | verified | 340 | 1 min 38 s | 0.95 | 1 | 0 |
| library/analysis/weighted-cosine-integrals | verified | 389 | 6 min 51 s | 1.24 | 1 | 0 |
| library/analysis/exponential-bounds | verified | 377 | 3 min 25 s | 0.96 | 1 | 0 |
| library/basis/sums-from-one | verified | 164 | 26 s | 0.22 | 1 | 0 |
| library/analysis/logarithm | verified | 250 | 1 min 07 s | 0.95 | 1 | 0 |
| library/analysis/floors | verified | 67 | 14 s | 0.18 | 1 | 0 |
| library/analysis/harmonic-sums | verified | 284 | 2 min 13 s | 1.19 | 1 | 0 |
| library/analysis/log-factorials | verified | 204 | 1 min 31 s | 1.3 | 1 | 0 |
| library/analysis/log-sums | verified | 302 | 2 min 30 s | 0.93 | 1 | 0 |
| library/number-theory/hyperbola-sums | verified | 468 | 2 min 02 s | 1.69 | 1 | 0 |
| library/number-theory/prime-power-sums | verified | 166 | 53 s | 2.35 | 1 | 0 |
| library/number-theory/prime-exponents | verified | 232 | 1 min 17 s | 2.36 | 1 | 0 |
| library/number-theory/mangoldt | verified | 69 | 57 s | 2.89 | 1 | 0 |
| library/number-theory/chebyshev-algebra | verified | 42 | 9 s | 0.16 | 1 | 0 |
| library/number-theory/chebyshev-functions | verified | 202 | 2 min 42 s | 3.51 | 1 | 0 |
| library/number-theory/moebius | verified | 400 | 3 min 46 s | 2.9 | 1 | 0 |
| library/number-theory/moebius-sums | verified | 71 | 48 s | 3.6 | 1 | 0 |
| library/number-theory/tatuzawa-iseki | verified | 116 | 1 min 56 s | 3.28 | 1 | 0 |
| library/number-theory/mertens-algebra | verified | 120 | 1 min 01 s | 0.18 | 1 | 0 |
| library/number-theory/floor-weights | verified | 157 | 1 min 00 s | 1.65 | 1 | 0 |
| library/number-theory/mertens | verified | 191 | 5 min 46 s | 3.9 | 1 | 0 |
| library/number-theory/selberg-algebra | verified | 215 | 1 min 50 s | 0.56 | 1 | 0 |
| library/number-theory/selberg-inner | verified | 140 | 5 min 17 s | 2.86 | 1 | 0 |
| library/number-theory/selberg-formula | verified | 99 | 5 min 12 s | 4.06 | 1 | 0 |
| library/number-theory/short-interval-sums | verified | 110 | 1 min 13 s | 1.88 | 1 | 0 |
| library/number-theory/short-intervals | verified | 91 | 4 min 06 s | 3.07 | 1 | 0 |
| library/number-theory/remainder-algebra | verified | 148 | 1 min 11 s | 0.66 | 1 | 0 |
| library/number-theory/remainder-identities | verified | 128 | 5 min 48 s | 3.61 | 1 | 0 |
| library/number-theory/partial-summation | verified | 448 | 5 min 05 s | 1.38 | 1 | 0 |
| library/number-theory/remainder-weights | verified | 102 | 4 min 25 s | 3.44 | 1 | 0 |
| library/number-theory/remainder-averages | verified | 55 | 3 min 29 s | 3.31 | 1 | 0 |
| library/number-theory/small-values-algebra | verified | 170 | 2 min 12 s | 1.9 | 1 | 0 |
| library/number-theory/remainder-small-values | verified | 186 | 8 min 21 s | 3.02 | 1 | 0 |
| library/number-theory/block-algebra | verified | 302 | 3 min 49 s | 0.96 | 1 | 0 |
| library/number-theory/improvement-algebra | verified | 186 | 2 min 28 s | 0.24 | 1 | 0 |
| library/number-theory/block-sums | verified | 234 | 4 min 55 s | 0.95 | 1 | 0 |
| library/number-theory/improvement-logs | verified | 132 | 2 min 19 s | 1.32 | 1 | 0 |
| library/number-theory/decay-parameters | verified | 87 | 1 min 27 s | 1.48 | 1 | 0 |
| library/number-theory/improvement-atoms | verified | 8 | 34 s | 0.69 | 1 | 0 |
| library/number-theory/remainder-blocks | verified | 97 | 5 min 45 s | 3.79 | 1 | 0 |
| library/number-theory/remainder-improvement | verified | 69 | 5 min 37 s | 3.27 | 1 | 0 |
| library/number-theory/remainder-decay | verified | 46 | 4 min 32 s | 4.02 | 1 | 0 |
| library/number-theory/pnt-algebra | verified | 204 | 1 min 22 s | 0.33 | 1 | 0 |
| library/number-theory/prime-count-growth | verified | 53 | 1 min 03 s | 3.29 | 1 | 0 |
| library/number-theory/pnt-limits | verified | 193 | 5 min 28 s | 3.46 | 1 | 0 |
| library/analysis/fractional-parts | verified | 61 | 24 s | 0.21 | 1 | 0 |
| library/analysis/turns | verified | 138 | 46 s | 0.88 | 1 | 0 |
| library/combinatorics/enumerated-sums | verified | 90 | 1 min 22 s | 0.32 | 1 | 0 |
| library/analysis/complex-sums | verified | 269 | 1 min 32 s | 0.7 | 1 | 0 |
| library/number-theory/closed-units | verified | 150 | 48 s | 0.32 | 1 | 0 |
| library/number-theory/phase-maps | verified | 344 | 14 min 18 s | 0.68 | 1 | 0 |
| library/number-theory/characters | verified | 371 | 33 min 08 s | 2.2 | 1 | 0 |
| library/number-theory/character-sums | verified | 292 | 28 min 33 s | 1.95 | 1 | 0 |
| library/number-theory/orthogonality | verified | 486 | 30 min 03 s | 1.15 | 1 | 0 |
| library/analysis/sum-tails | verified | 400 | 17 min 08 s | 1.51 | 1 | 0 |
| library/analysis/root-sums | verified | 129 | 4 min 44 s | 0.88 | 1 | 0 |
| library/number-theory/l-values | verified | 370 | 17 min 02 s | 2.72 | 1 | 0 |
| library/number-theory/character-mertens | verified | 401 | 42 min 49 s | 6.07 | 1 | 0 |
| library/number-theory/lqx-sums | verified | 4 | 1 min 33 s | 3.07 | 1 | 0 |
| library/number-theory/character-zeros | verified | 170 | 19 min 24 s | 6.52 | 1 | 0 |
| library/number-theory/prime-power-tails | verified | 402 | 21 min 56 s | 3.27 | 1 | 0 |
| library/number-theory/principal-character | verified | 316 | 16 min 59 s | 3.45 | 1 | 0 |
| library/number-theory/divisor-character-sums | verified | 226 | 4 min 55 s | 3.02 | 1 | 0 |
| library/number-theory/real-characters | verified | 196 | 11 min 38 s | 2.67 | 2 | 0 |
| library/number-theory/real-nonvanishing | verified | 423 | 37 min 43 s | 2.9 | 1 | 0 |
| library/number-theory/character-totals | verified | 157 | 24 min 31 s | 4.54 | 1 | 0 |
| library/number-theory/residue-mertens | verified | 475 | 54 min 41 s | 6.33 | 1 | 0 |
| library/analysis/wallis-products | verified | 156 | 49 s | 0.91 | 1 | 0 |
| library/analysis/inner-products | verified | 240 | 4 min 43 s | 0.95 | 1 | 0 |
| library/analysis/bessel-inequality | verified | 179 | 2 min 17 s | 1.02 | 1 | 0 |
| library/analysis/sine-waves | verified | 372 | 6 min 17 s | 1.09 | 1 | 0 |
| library/analysis/quotient-continuity | verified | 165 | 2 min 59 s | 1.11 | 1 | 0 |
| library/analysis/fourier-tools | verified | 249 | 4 min 38 s | 1.31 | 1 | 0 |
| library/analysis/extended-numbers | verified | 345 | 47 s | 0.39 | 1 | 0 |
| library/analysis/sigma-algebras | verified | 199 | 46 s | 0.2 | 1 | 0 |
| library/analysis/measures | verified | 177 | 1 min 12 s | 0.31 | 1 | 0 |
| library/analysis/outer-measures | verified | 504 | 6 min 26 s | 0.43 | 1 | 0 |
| library/number-theory/pairing | verified | 137 | 12 s | 0.28 | 1 | 0 |
| library/analysis/series-rearrangement | verified | 335 | 1 min 04 s | 0.45 | 1 | 0 |
| library/analysis/generated-outer-measures | verified | 291 | 2 min 21 s | 0.51 | 1 | 0 |
| library/analysis/half-open-intervals | verified | 307 | 1 min 40 s | 0.46 | 1 | 0 |
| library/analysis/lebesgue-measure | verified | 251 | 1 min 57 s | 0.69 | 1 | 0 |
| library/analysis/integration | verified | 500 | 5 min 58 s | 0.52 | 1 | 0 |
| library/analysis/layer-refinement | verified | 294 | 2 min 04 s | 0.92 | 1 | 0 |
| library/analysis/integrals-over-sets | verified | 136 | 3 min 05 s | 0.55 | 1 | 0 |
| library/analysis/series-prefixes | verified | 316 | 1 min 29 s | 0.7 | 1 | 0 |
| library/analysis/constant-shifts | verified | 258 | 4 min 33 s | 0.99 | 1 | 0 |
| library/analysis/measurable-sums | verified | 220 | 1 min 36 s | 0.73 | 1 | 0 |
| library/analysis/staircases | verified | 309 | 5 min 52 s | 0.78 | 1 | 0 |
| library/analysis/integral-additivity | verified | 242 | 8 min 24 s | 2.15 | 1 | 0 |
| library/analysis/integral-sigma-additivity | verified | 150 | 2 min 35 s | 0.65 | 1 | 0 |
| library/analysis/integral-scaling | verified | 339 | 5 min 08 s | 0.98 | 1 | 0 |
| library/analysis/measurable-limits | verified | 242 | 5 min 11 s | 0.76 | 1 | 0 |
| library/analysis/measurable-products | verified | 234 | 2 min 22 s | 0.9 | 1 | 0 |
| library/analysis/extended-products | verified | 191 | 47 s | 0.79 | 1 | 0 |
| library/analysis/probability-spaces | verified | 127 | 1 min 01 s | 0.76 | 1 | 0 |
| library/analysis/independence | verified | 341 | 12 min 56 s | 0.82 | 1 | 0 |
| library/analysis/variance | verified | 186 | 1 min 41 s | 0.96 | 1 | 0 |
| library/analysis/signed-maps | verified | 181 | 3 min 57 s | 0.81 | 1 | 0 |
| library/analysis/signed-integrals | verified | 289 | 6 min 13 s | 0.81 | 1 | 0 |
| library/analysis/stopping-times | verified | 198 | 4 min 07 s | 0.93 | 1 | 0 |
| library/analysis/optional-stopping | verified | 311 | 4 min 49 s | 1.05 | 1 | 0 |
| library/analysis/fatou | verified | 192 | 6 min 27 s | 0.89 | 1 | 0 |
| library/analysis/signed-arithmetic | verified | 443 | 20 min 57 s | 1.18 | 1 | 0 |
| library/analysis/integral-linearity | verified | 271 | 11 min 00 s | 1.73 | 1 | 0 |
| library/analysis/dominated-convergence | verified | 245 | 17 min 32 s | 1.68 | 1 | 0 |
| library/analysis/lebesgue-invariance | verified | 326 | 17 min 14 s | 1.21 | 1 | 0 |
| library/analysis/open-intervals | verified | 7 | 4 s | 0.22 | 1 | 0 |
| library/analysis/open-sets | verified | 198 | 4 min 03 s | 1.15 | 1 | 0 |
| library/analysis/trace-measures | verified | 64 | 30 s | 0.52 | 1 | 0 |
| library/analysis/set-integral-bounds | verified | 147 | 4 min 37 s | 1.6 | 1 | 0 |
| library/analysis/interval-measure | verified | 36 | 51 s | 1.26 | 1 | 0 |
| library/analysis/map-increments | verified | 26 | 14 s | 0.25 | 1 | 0 |
| library/analysis/interval-integrals | verified | 153 | 9 min 25 s | 1.41 | 1 | 0 |
| library/analysis/continuous-bounds | verified | 94 | 1 min 10 s | 0.7 | 1 | 0 |
| library/analysis/continuous-integrals | verified | 37 | 3 min 25 s | 1.7 | 1 | 0 |
| library/analysis/real-products | verified | 141 | 10 min 01 s | 1.34 | 1 | 0 |
| library/analysis/real-independence | verified | 76 | 1 min 28 s | 1.0 | 1 | 0 |
| library/analysis/product-expectation | verified | 20 | 1 min 50 s | 1.46 | 1 | 0 |
| library/analysis/capped-integrals | verified | 0 | 5 s | 0.58 | 1 | 0 |
| library/analysis/orthogonal-sums | verified | 157 | 8 min 04 s | 1.23 | 1 | 0 |
| library/analysis/partial-sum-maps | verified | 133 | 5 min 53 s | 1.79 | 1 | 0 |
| library/analysis/centred-maps | verified | 71 | 1 min 56 s | 1.72 | 1 | 0 |
| library/analysis/markov-bound | verified | 10 | 27 s | 0.87 | 1 | 0 |
| library/analysis/square-deviations | verified | 60 | 1 min 39 s | 1.35 | 1 | 0 |
| library/analysis/centred-trains | verified | 74 | 2 min 21 s | 1.7 | 1 | 0 |
| library/analysis/weak-law | verified | 116 | 6 min 34 s | 1.25 | 1 | 0 |
| library/analysis/stochastic-independence | verified | 276 | 2 min 14 s | 0.94 | 1 | 0 |
| library/analysis/map-series | verified | 242 | 4 min 57 s | 1.03 | 1 | 0 |
| library/analysis/weighted-covers | verified | 119 | 1 min 22 s | 0.92 | 1 | 0 |
| library/analysis/sections | verified | 65 | 58 s | 0.99 | 1 | 0 |
| library/analysis/rectangle-gauge | verified | 107 | 1 min 48 s | 0.92 | 1 | 0 |
| library/analysis/rectangles | verified | 167 | 5 min 01 s | 0.89 | 1 | 0 |
| library/analysis/gauge-splitting | verified | 75 | 1 min 04 s | 0.71 | 1 | 0 |
| library/analysis/rectangle-splitting | verified | 140 | 2 min 36 s | 1.01 | 1 | 0 |
| library/analysis/product-measure | verified | 105 | 3 min 46 s | 1.12 | 1 | 0 |
| library/analysis/images | verified | 98 | 34 s | 0.25 | 1 | 0 |
| library/analysis/preserved-measures | verified | 44 | 23 s | 0.53 | 1 | 0 |
| library/analysis/gauge-preservation | verified | 56 | 21 s | 0.84 | 1 | 0 |
| library/analysis/paired-maps | verified | 46 | 21 s | 0.25 | 1 | 0 |
| library/analysis/rectangle-preservation | verified | 35 | 1 min 41 s | 0.83 | 1 | 0 |
| library/analysis/product-preservation | verified | 28 | 1 min 39 s | 1.27 | 1 | 0 |
| library/analysis/pulled-measures | verified | 210 | 2 min 10 s | 4.98 | 1 | 0 |
| library/analysis/tuples | verified | 90 | 39 s | 1.2 | 1 | 0 |
| library/analysis/tuple-splitting | verified | 86 | 48 s | 1.33 | 1 | 0 |
| library/analysis/tuple-translations | verified | 78 | 58 s | 1.07 | 1 | 0 |
| library/analysis/tuple-measures | verified | 25 | 47 s | 4.49 | 1 | 0 |
| library/analysis/lebesgue-line-maps | verified | 33 | 38 s | 1.42 | 1 | 0 |
| library/analysis/tuple-sets | verified | 79 | 29 s | 0.25 | 1 | 0 |
| library/analysis/unit-mass | verified | 70 | 30 s | 0.74 | 1 | 0 |
| library/analysis/box-measures | verified | 19 | 50 s | 5.35 | 1 | 0 |
| library/analysis/box-base | verified | 19 | 28 s | 3.58 | 1 | 0 |
| library/analysis/product-slab | verified | 44 | 1 min 36 s | 4.29 | 1 | 0 |
| library/analysis/box-ladders | verified | 29 | 40 s | 4.54 | 1 | 0 |
| library/analysis/lebesgue-n | verified | 56 | 2 min 25 s | 4.66 | 1 | 0 |
| library/analysis/even-floors | verified | 69 | 21 s | 0.22 | 1 | 0 |
| library/analysis/even-tuples | verified | 76 | 38 s | 1.12 | 1 | 0 |
| library/analysis/even-enumeration | verified | 89 | 20 s | 0.32 | 1 | 0 |
| library/analysis/lattice-pieces | verified | 65 | 32 s | 0.37 | 1 | 0 |
| library/analysis/lattice-collisions | verified | 80 | 1 min 59 s | 0.39 | 1 | 0 |
| library/analysis/blichfeldt | verified | 77 | 1 min 20 s | 0.58 | 1 | 0 |
| library/analysis/integer-points | verified | 73 | 1 min 52 s | 1.14 | 1 | 0 |
| library/combinatorics/kuhn-labellings | verified | 16 | 29 s | 0.19 | 1 | 0 |
| library/combinatorics/kuhn-plane | verified | 283 | 3 min 32 s | 0.52 | 1 | 0 |
| library/analysis/tuple-sums | verified | 368 | 7 min 08 s | 0.92 | 1 | 0 |
| library/analysis/tuple-sequences | verified | 220 | 4 min 25 s | 0.89 | 1 | 0 |
| library/analysis/cube-fixed-points | verified | 235 | 20 min 25 s | 0.85 | 1 | 0 |
| library/analysis/nearest-points | verified | 181 | 7 min 57 s | 1.11 | 1 | 0 |
| library/analysis/brouwer-reduction | verified | 144 | 10 min 24 s | 1.6 | 1 | 0 |
| library/combinatorics/paired-classes | verified | 46 | 1 min 06 s | 0.43 | 1 | 0 |
| library/combinatorics/index-counting | verified | 95 | 1 min 43 s | 0.32 | 1 | 0 |
| library/combinatorics/kuhn-simplices | verified | 265 | 7 min 15 s | 0.51 | 1 | 0 |
| library/combinatorics/kuhn-pairings | verified | 105 | 10 min 05 s | 0.75 | 1 | 0 |
| library/combinatorics/kuhn-counting | verified | 143 | 13 min 32 s | 0.6 | 1 | 0 |
| library/combinatorics/kuhn-boundary | verified | 131 | 14 min 58 s | 0.78 | 1 | 0 |
| library/combinatorics/kuhn-faces | verified | 204 | 29 min 39 s | 1.51 | 1 | 0 |
| library/combinatorics/kuhn-lemma | verified | 71 | 2 min 29 s | 1.02 | 1 | 0 |
| library/analysis/box-blichfeldt | verified | 17 | 41 s | 5.02 | 1 | 0 |
| library/analysis/box-minkowski | verified | 16 | 45 s | 5.38 | 1 | 0 |
| library/analysis/generated-sigma-algebras | verified | 32 | 6 s | 0.18 | 1 | 0 |
| library/analysis/dynkin-systems | verified | 244 | 51 s | 0.21 | 1 | 0 |
| library/analysis/measure-uniqueness | verified | 123 | 1 min 04 s | 0.46 | 1 | 0 |
| library/analysis/section-measurability | verified | 163 | 1 min 56 s | 1.06 | 1 | 0 |
| library/analysis/section-maps | verified | 449 | 9 min 47 s | 1.32 | 1 | 0 |
| library/analysis/positive-scales | verified | 3 | 22 s | 0.85 | 1 | 0 |
| library/analysis/map-sections | verified | 173 | 9 min 01 s | 2.16 | 1 | 0 |
| library/analysis/section-integrals | verified | 243 | 15 min 11 s | 2.2 | 1 | 0 |
| library/analysis/tonelli | verified | 62 | 9 min 26 s | 1.31 | 1 | 0 |
| library/analysis/fubini-tools | verified | 9 | 29 s | 1.62 | 1 | 0 |
| library/analysis/fubini | verified | 93 | 8 min 04 s | 1.23 | 1 | 0 |
| library/analysis/tonelli-fubini | verified | 35 | 8 min 23 s | 2.15 | 1 | 0 |
| library/analysis/lebesgue-exhaustion | verified | 77 | 23 s | 0.7 | 1 | 0 |
| library/analysis/square-products | verified | 10 | 2 min 21 s | 1.37 | 1 | 0 |
| library/analysis/plane-measure | verified | 35 | 1 min 32 s | 1.37 | 1 | 0 |
| library/analysis/dyadic-gaps | verified | 35 | 41 s | 1.31 | 1 | 0 |
| library/analysis/graph-regions | verified | 135 | 7 min 02 s | 1.51 | 1 | 0 |
| library/analysis/integral-transfer | verified | 52 | 1 min 02 s | 0.74 | 1 | 0 |
| library/analysis/region-integrals | verified | 75 | 6 min 12 s | 1.32 | 1 | 0 |
| library/analysis/region-areas | verified | 14 | 1 min 27 s | 1.96 | 1 | 0 |
| library/analysis/plane-areas | verified | 12 | 1 min 58 s | 2.48 | 1 | 0 |
| library/analysis/plane-sections | verified | 3 | 31 s | 1.35 | 1 | 0 |
| library/analysis/graph-bands | verified | 186 | 4 min 40 s | 1.4 | 1 | 0 |
| library/analysis/band-sections | verified | 149 | 14 min 25 s | 1.0 | 1 | 0 |
| library/analysis/plane-cavalieri | verified | 104 | 21 min 09 s | 2.24 | 1 | 0 |
| library/analysis/continuous-minima | verified | 63 | 19 s | 0.24 | 1 | 0 |
| library/analysis/planar-maps | verified | 260 | 7 min 39 s | 0.46 | 1 | 0 |
| library/analysis/band-bounds | verified | 191 | 9 min 22 s | 0.53 | 1 | 0 |
| library/analysis/substitution | verified | 287 | 11 min 17 s | 0.76 | 1 | 0 |
| library/analysis/boundary-paths | verified | 208 | 57 min 59 s | 1.02 | 1 | 0 |
| library/analysis/path-chains | verified | 180 | 26 min 40 s | 2.2 | 1 | 0 |
| library/analysis/cell-sums | verified | 24 | 16 min 51 s | 1.38 | 1 | 0 |
| library/analysis/planar-restrictions | verified | 81 | 5 min 15 s | 0.68 | 1 | 0 |
| library/analysis/plane-open-sets | verified | 206 | 17 min 30 s | 1.32 | 1 | 0 |
| library/analysis/band-measurability | verified | 170 | 16 min 13 s | 1.46 | 1 | 0 |
| library/analysis/line-transfer | verified | 107 | 8 min 41 s | 2.02 | 1 | 0 |
| library/analysis/band-integrals | verified | 129 | 49 min 05 s | 3.27 | 1 | 0 |
| library/analysis/plane-swap | verified | 168 | 45 min 56 s | 5.76 | 1 | 0 |
| library/analysis/uniform-distributions | verified | 54 | 51 s | 0.76 | 1 | 0 |
| library/analysis/integral-pieces | verified | 64 | 1 min 34 s | 0.67 | 1 | 0 |
| library/geometry/triangle-sections | verified | 525 | 30 min 37 s | 2.27 | 1 | 0 |
| library/analysis/discs | verified | 121 | 37 s | 0.27 | 1 | 0 |
| library/analysis/disc-bands | verified | 42 | 6 min 32 s | 1.88 | 1 | 0 |
| library/analysis/tangent-inequality | verified | 178 | 1 min 51 s | 1.22 | 1 | 0 |
| library/analysis/end-derivatives | verified | 67 | 28 s | 0.42 | 1 | 0 |
| library/analysis/level-values | verified | 2 | 8 s | 0.26 | 1 | 0 |
| library/analysis/isoperimetric-algebra | verified | 340 | 4 min 19 s | 0.96 | 1 | 0 |
| library/analysis/integral-zeros | verified | 309 | 12 min 35 s | 1.46 | 1 | 0 |
| library/analysis/curve-speeds | verified | 214 | 11 min 59 s | 1.47 | 1 | 0 |
| library/analysis/curve-lengths | verified | 118 | 26 min 19 s | 1.98 | 1 | 0 |
| library/analysis/curve-areas | verified | 128 | 33 min 29 s | 1.57 | 1 | 0 |
| library/analysis/cotangent-weights | verified | 170 | 21 min 08 s | 1.96 | 2 | 0 |
| library/analysis/wirtinger-weights | verified | 349 | 48 min 13 s | 1.66 | 1 | 0 |
| library/analysis/half-arcs | verified | 210 | 34 min 09 s | 2.21 | 1 | 0 |
| library/analysis/circle-runs | verified | 303 | 1 h 02 min | 1.95 | 1 | 0 |
| library/analysis/isoperimetric-normal | verified | 185 | 24 min 24 s | 2.1 | 1 | 0 |
| library/analysis/vertical-region-data | verified | 14 | 3 min 03 s | 1.86 | 1 | 0 |
| library/algebra/convolution | verified | 121 | 36 s | 0.34 | 1 | 0 |
| library/algebra/cauchy-products | verified | 234 | 40 s | 0.35 | 1 | 0 |
| library/algebra/series-derivatives | verified | 147 | 29 s | 0.37 | 1 | 0 |
| library/algebra/sigmoid-sequences | verified | 150 | 34 s | 0.46 | 1 | 0 |
| library/algebra/series-tools | verified | 179 | 29 s | 0.52 | 1 | 0 |
| library/algebra/series-bounds | verified | 141 | 26 s | 0.45 | 1 | 0 |
| library/algebra/power-towers | verified | 256 | 1 min 19 s | 0.53 | 1 | 0 |
| library/algebra/descents | verified | 277 | 2 min 49 s | 0.77 | 1 | 0 |
| library/algebra/hermite-identity | verified | 157 | 1 min 57 s | 0.73 | 1 | 0 |
| library/algebra/hermite-integrality | verified | 134 | 41 s | 0.66 | 1 | 0 |
| library/algebra/hermite-upper-bound | verified | 151 | 1 min 04 s | 0.78 | 1 | 0 |
| library/algebra/hermite-lower-bound | verified | 158 | 1 min 12 s | 0.76 | 1 | 0 |
| library/algebra/hermite-bound | verified | 186 | 1 min 16 s | 0.89 | 1 | 0 |
| library/analysis/factorial-gates | verified | 39 | 28 s | 1.42 | 1 | 0 |
| library/analysis/sine-cosine-tails | verified | 124 | 40 s | 0.89 | 1 | 0 |
| library/algebra/complex-series | verified | 81 | 40 s | 0.69 | 1 | 0 |
| library/algebra/complex-series-ring | verified | 289 | 1 min 03 s | 0.57 | 1 | 0 |
| library/algebra/complex-series-derivatives | verified | 146 | 36 s | 0.64 | 1 | 0 |
| library/algebra/exponential-recursion | verified | 28 | 20 s | 0.41 | 1 | 0 |
| library/algebra/formal-exponentials | verified | 205 | 1 min 46 s | 0.7 | 1 | 0 |
| library/algebra/linear-factors | verified | 174 | 56 s | 0.81 | 1 | 0 |
| library/algebra/series-ladders | verified | 203 | 2 min 13 s | 0.66 | 1 | 0 |
| library/algebra/series-arithmetic | verified | 141 | 56 s | 0.66 | 1 | 0 |
| library/algebra/series-shifts | verified | 215 | 2 min 00 s | 0.64 | 1 | 0 |
| library/algebra/series-substitution | verified | 212 | 2 min 36 s | 0.75 | 1 | 0 |
| library/algebra/series-polynomials | verified | 214 | 1 min 51 s | 0.9 | 1 | 0 |
| library/algebra/simple-roots | verified | 225 | 3 min 31 s | 0.82 | 1 | 0 |
| library/algebra/taylor-families | verified | 201 | 1 min 32 s | 0.95 | 1 | 0 |
| library/algebra/newton-slopes | verified | 256 | 4 min 58 s | 0.88 | 1 | 0 |
| library/algebra/order-drop | verified | 132 | 1 min 27 s | 0.88 | 1 | 0 |
| library/algebra/newton-descent | verified | 158 | 2 min 12 s | 0.71 | 1 | 0 |
| library/algebra/puiseux-series | verified | 129 | 1 min 17 s | 0.75 | 1 | 0 |
| library/algebra/puiseux-field | verified | 221 | 2 min 56 s | 0.76 | 1 | 0 |
| library/algebra/puiseux-polynomials | verified | 333 | 7 min 01 s | 1.01 | 1 | 0 |
| library/algebra/newton-identities | verified | 156 | 52 s | 0.66 | 1 | 0 |
| library/algebra/power-sum-series | verified | 216 | 1 min 32 s | 0.62 | 1 | 0 |
| library/algebra/series-twists | verified | 188 | 2 min 15 s | 0.89 | 1 | 0 |
| library/algebra/dampers | verified | 263 | 1 min 30 s | 0.95 | 1 | 0 |
| library/algebra/subset-sums | verified | 103 | 1 min 21 s | 0.88 | 1 | 0 |
| library/algebra/series-splitting | verified | 108 | 1 min 06 s | 1.02 | 1 | 0 |
| library/algebra/root-splitting | verified | 42 | 1 min 08 s | 1.78 | 1 | 0 |
| library/algebra/complex-subfields | verified | 314 | 1 min 18 s | 0.85 | 1 | 0 |
| library/algebra/field-polynomials | verified | 158 | 5 min 10 s | 1.15 | 1 | 0 |
| library/algebra/polynomial-arithmetic | verified | 361 | 10 min 03 s | 0.89 | 1 | 0 |
| library/algebra/simple-extensions | verified | 249 | 3 min 44 s | 1.16 | 1 | 0 |
| library/algebra/field-symmetries | verified | 219 | 4 min 23 s | 0.91 | 1 | 0 |
| library/algebra/polynomial-roots | verified | 340 | 4 min 38 s | 0.89 | 1 | 0 |
| library/algebra/abelian-steps | verified | 253 | 4 min 22 s | 1.01 | 1 | 0 |
| library/algebra/quintic-algebra | verified | 190 | 4 min 37 s | 3.99 | 1 | 0 |
| library/algebra/quintic-pairs | verified | 251 | 2 min 23 s | 3.96 | 1 | 0 |
| library/algebra/quintic-descent | verified | 411 | 2 min 17 s | 0.53 | 1 | 0 |
| library/algebra/quintic-rationals | verified | 72 | 1 min 45 s | 2.89 | 1 | 0 |
| library/analysis/quintic-real-roots | verified | 177 | 1 min 56 s | 0.54 | 1 | 0 |
| library/algebra/quintic-orbits | verified | 424 | 16 min 26 s | 3.05 | 1 | 0 |
| library/algebra/quintic-conjugation | verified | 312 | 5 min 02 s | 3.83 | 1 | 0 |
| library/algebra/radical-numbers | verified | 281 | 3 min 31 s | 4.1 | 1 | 0 |
| library/algebra/monic-roots | verified | 9 | 39 s | 1.19 | 1 | 0 |
| library/algebra/unity-generators | verified | 96 | 1 min 01 s | 1.18 | 1 | 0 |
| library/algebra/rotated-roots | verified | 211 | 3 min 39 s | 0.91 | 1 | 1 |
| library/algebra/series-integrality | verified | 333 | 2 min 36 s | 1.14 | 1 | 0 |
| library/algebra/lindemann-stages | verified | 196 | 1 min 43 s | 1.06 | 1 | 0 |
| library/algebra/series-growth | verified | 292 | 2 min 38 s | 1.1 | 1 | 0 |
| library/algebra/partial-sum-bounds | verified | 126 | 1 min 01 s | 0.97 | 1 | 0 |
| library/algebra/lindemann-data | verified | 152 | 1 min 28 s | 1.1 | 1 | 0 |
| library/algebra/lindemann-roots | verified | 130 | 2 min 58 s | 1.4 | 1 | 0 |
| library/algebra/weighted-sums | verified | 189 | 3 min 07 s | 1.72 | 1 | 0 |
| library/algebra/weighted-rests | verified | 288 | 7 min 18 s | 1.58 | 1 | 0 |
| library/algebra/feed-sequences | verified | 250 | 3 min 14 s | 1.36 | 1 | 0 |
| library/algebra/twist-stages | verified | 211 | 3 min 37 s | 1.4 | 1 | 0 |
| library/algebra/twist-sums | verified | 119 | 3 min 31 s | 1.44 | 1 | 0 |
| library/algebra/lexical-tops | verified | 151 | 6 min 15 s | 1.49 | 1 | 0 |
| library/algebra/square-sums | verified | 186 | 2 min 25 s | 0.56 | 1 | 0 |
| library/algebra/pair-weights | verified | 188 | 4 min 02 s | 1.16 | 1 | 0 |
| library/algebra/root-lists | verified | 228 | 7 min 38 s | 1.17 | 1 | 0 |
| library/algebra/integer-polynomials | verified | 254 | 8 min 56 s | 1.65 | 1 | 0 |
| library/analysis/complex-exponential | verified | 334 | 7 min 06 s | 1.66 | 1 | 0 |
| library/analysis/twist-settling | verified | 100 | 3 min 21 s | 1.53 | 1 | 0 |
| library/analysis/exp-unity | verified | 230 | 5 min 56 s | 1.89 | 1 | 0 |
| library/analysis/lindemann-core | verified | 100 | 5 min 13 s | 1.98 | 1 | 0 |
| library/combinatorics/permutation-cycles | verified | 210 | 3 min 11 s | 0.2 | 1 | 0 |
| library/combinatorics/cycle-exchange | verified | 384 | 6 min 23 s | 0.32 | 1 | 0 |
| library/combinatorics/pair-removal | verified | 195 | 7 min 10 s | 0.3 | 1 | 0 |
| library/combinatorics/element-counts | verified | 38 | 14 s | 1.0 | 1 | 0 |
| library/combinatorics/four-colours | verified | 20 | 13 s | 0.5 | 1 | 0 |
| library/combinatorics/squared-paper | verified | 4 | 22 s | 1.05 | 1 | 0 |
| library/combinatorics/paper-colourings | verified | 0 | 1 s | 0.22 | 1 | 0 |
| library/combinatorics/paper-pieces | verified | 81 | 50 s | 0.93 | 1 | 0 |
| library/combinatorics/bridged-pieces | verified | 93 | 2 min 14 s | 0.85 | 1 | 0 |
| library/combinatorics/final-statements | verified | 34 | 1 min 00 s | 1.2 | 1 | 0 |
| library/combinatorics/limit-colourings | verified | 77 | 2 min 16 s | 0.82 | 1 | 0 |
| library/graph-theory/dart-systems | verified | 90 | 3 min 13 s | 0.37 | 1 | 0 |
| library/graph-theory/linked-sets | verified | 99 | 2 min 47 s | 0.79 | 1 | 0 |
| library/graph-theory/euler-inequality | verified | 223 | 4 min 42 s | 0.37 | 2 | 0 |
| library/graph-theory/planar-systems | verified | 430 | 13 min 02 s | 1.38 | 1 | 0 |
| library/graph-theory/separating-circuits | verified | 349 | 7 min 43 s | 0.82 | 1 | 0 |
| library/graph-theory/noncrossing-sets | verified | 173 | 8 min 24 s | 0.78 | 1 | 0 |
| library/graph-theory/collapsed-systems | verified | 291 | 18 min 13 s | 0.76 | 1 | 0 |
| library/graph-theory/coloured-systems | verified | 22 | 1 min 04 s | 0.73 | 1 | 0 |
| library/graph-theory/four-colourings | verified | 146 | 10 min 40 s | 0.74 | 1 | 0 |
| library/graph-theory/least-counterexamples | verified | 393 | 25 min 26 s | 1.49 | 1 | 0 |
| library/graph-theory/circuit-sides | verified | 171 | 9 min 17 s | 1.1 | 1 | 0 |
| library/graph-theory/short-circuits | verified | 214 | 20 min 36 s | 1.23 | 1 | 0 |
| library/graph-theory/critical-circuits | verified | 406 | 21 min 15 s | 1.75 | 1 | 0 |
| library/graph-theory/chordless-circuits | verified | 206 | 14 min 33 s | 1.85 | 1 | 0 |
| library/graph-theory/kempe-chains | verified | 290 | 23 min 35 s | 1.74 | 1 | 0 |
| library/graph-theory/tight-systems | verified | 77 | 16 s | 0.32 | 1 | 0 |
| library/graph-theory/circuit-colourings | verified | 225 | 11 min 53 s | 1.14 | 1 | 0 |
| library/graph-theory/four-circuits | verified | 273 | 18 min 32 s | 1.14 | 1 | 0 |
| library/graph-theory/five-circuits | verified | 514 | 43 min 34 s | 1.49 | 1 | 0 |
| library/graph-theory/critical-neighbours | verified | 71 | 9 min 41 s | 1.34 | 1 | 0 |
| library/graph-theory/obstinate-systems | verified | 0 | 4 s | 0.33 | 1 | 0 |
| library/graph-theory/kempe-maps | verified | 107 | 7 min 47 s | 0.97 | 1 | 0 |
| library/graph-theory/patches | verified | 0 | 5 s | 0.37 | 1 | 0 |
| library/graph-theory/patch-embeddings | verified | 282 | 16 min 22 s | 1.23 | 1 | 0 |
| library/graph-theory/contracts | verified | 614 | 36 min 08 s | 1.03 | 1 | 0 |
| library/graph-theory/patch-colourings | verified | 0 | 7 s | 0.39 | 1 | 0 |
| library/graph-theory/reducible-patches | verified | 389 | 23 min 42 s | 1.06 | 1 | 0 |
| library/graph-theory/discharging | verified | 356 | 11 min 26 s | 1.32 | 1 | 0 |
| library/graph-theory/critical-obstinate | verified | 49 | 2 min 53 s | 1.31 | 1 | 0 |
| library/graph-theory/unavoidable-patches | verified | 3 | 25 s | 1.23 | 1 | 0 |
| library/graph-theory/no-obstinate-systems | verified | 44 | 2 min 11 s | 1.22 | 1 | 0 |
| library/graph-theory/four-colour-systems | verified | 24 | 1 min 08 s | 1.68 | 1 | 0 |
| library/graph-theory/numbered-darts | verified | 118 | 6 min 49 s | 0.68 | 1 | 0 |
| library/graph-theory/cylinder-grids | verified | 464 | 38 min 13 s | 1.95 | 1 | 0 |
| library/graph-theory/paper-cylinders | verified | 335 | 34 min 28 s | 1.93 | 1 | 0 |
| library/graph-theory/paper-maps | verified | 108 | 14 min 08 s | 1.69 | 1 | 0 |
| library/graph-theory/paper-colouring | verified | 11 | 1 min 18 s | 1.84 | 1 | 0 |
| library/geometry/countries | verified | 57 | 1 min 32 s | 0.89 | 1 | 0 |
| library/geometry/square-countries | verified | 232 | 4 min 54 s | 0.9 | 1 | 0 |
| library/geometry/plane-cells | verified | 179 | 3 min 08 s | 0.75 | 1 | 0 |
| library/geometry/joined-points | verified | 70 | 1 min 07 s | 0.83 | 1 | 0 |
| library/geometry/border-points | verified | 110 | 3 min 47 s | 0.7 | 1 | 0 |
| library/geometry/drawn-countries | verified | 228 | 11 min 54 s | 0.72 | 1 | 0 |
| library/geometry/coloured-countries | verified | 127 | 6 min 03 s | 0.62 | 1 | 0 |
| library/graph-theory/face-stars | verified | 308 | 22 min 06 s | 0.78 | 1 | 0 |
| library/graph-theory/planar-colourings | verified | 7 | 54 s | 2.05 | 1 | 0 |
| theorems/001-irrationality-of-sqrt-2 | verified | 71 | 24 s | 0.45 | 1 | 0 |
| theorems/002-fundamental-theorem-of-algebra | verified | 462 | 3 min 34 s | 0.78 | 1 | 0 |
| theorems/003-denumerability-of-the-rationals | verified | 174 | 36 s | 0.28 | 1 | 0 |
| theorems/004-pythagorean-theorem | verified | 45 | 24 s | 0.16 | 1 | 0 |
| theorems/005-prime-number-theorem | verified | 12 | 3 min 02 s | 3.0 | 1 | 0 |
| theorems/006-goedels-incompleteness-theorem | verified | 33 | 16 s | 0.95 | 1 | 0 |
| theorems/007-quadratic-reciprocity | verified | 462 | 3 min 20 s | 0.86 | 1 | 0 |
| theorems/008-trisecting-the-angle-and-doubling-the-cube | verified | 596 | 5 min 35 s | 1.76 | 1 | 0 |
| theorems/009-area-of-a-circle | verified | 440 | 7 min 08 s | 1.08 | 1 | 0 |
| theorems/009a-semicircle-bands | verified | 32 | 1 min 11 s | 1.16 | 1 | 0 |
| theorems/009b-area-of-the-disc | verified | 9 | 3 min 03 s | 2.63 | 1 | 0 |
| theorems/010-eulers-theorem | verified | 296 | 1 min 44 s | 0.29 | 1 | 0 |
| theorems/014-basel-problem | verified | 289 | 2 min 09 s | 1.26 | 1 | 0 |
| theorems/015-fundamental-theorem-of-calculus | verified | 8 | 20 s | 0.71 | 1 | 0 |
| theorems/016-insolvability-of-higher-degree-equations | verified | 219 | 5 min 04 s | 3.58 | 1 | 0 |
| theorems/017-de-moivre | verified | 58 | 19 s | 0.91 | 1 | 0 |
| theorems/018-liouvilles-theorem | verified | 312 | 1 min 52 s | 0.4 | 1 | 0 |
| theorems/019-four-squares | verified | 658 | 6 min 38 s | 1.31 | 1 | 0 |
| theorems/020-sum-of-two-squares | verified | 469 | 3 min 31 s | 2.04 | 1 | 0 |
| theorems/011-infinitude-of-primes | verified | 24 | 3 s | 0.19 | 1 | 0 |
| theorems/012-independence-of-the-parallel-postulate | verified | 6 | 15 s | 1.23 | 1 | 0 |
| library/polytopes/space-vectors | verified | 200 | 45 s | 0.25 | 1 | 0 |
| library/polytopes/space-products | verified | 246 | 51 s | 0.47 | 1 | 0 |
| library/polytopes/convex-hulls | verified | 158 | 42 s | 0.72 | 1 | 0 |
| library/polytopes/finite-extrema | verified | 123 | 50 s | 0.2 | 1 | 0 |
| library/polytopes/polytope-faces | verified | 208 | 1 min 21 s | 0.87 | 1 | 0 |
| library/polytopes/polytope-edges | verified | 202 | 1 min 07 s | 0.76 | 1 | 0 |
| library/polytopes/quadratic-tails | verified | 129 | 48 s | 0.47 | 1 | 0 |
| library/polytopes/generic-heights | verified | 218 | 3 min 01 s | 0.78 | 1 | 0 |
| library/polytopes/two-extremes | verified | 216 | 2 min 03 s | 0.81 | 1 | 0 |
| library/polytopes/facet-corners | verified | 203 | 4 min 11 s | 0.94 | 1 | 0 |
| library/polytopes/corner-edges | verified | 165 | 10 min 13 s | 0.77 | 1 | 0 |
| library/polytopes/edge-lines | verified | 95 | 3 min 33 s | 0.88 | 1 | 0 |
| library/polytopes/edge-fan | verified | 127 | 6 min 40 s | 0.7 | 1 | 0 |
| library/polytopes/edge-cuts | verified | 95 | 11 min 58 s | 0.67 | 1 | 0 |
| library/polytopes/edge-facets | verified | 62 | 4 min 37 s | 0.68 | 1 | 0 |
| library/polytopes/crossing-pairs | verified | 37 | 1 min 23 s | 0.7 | 1 | 0 |
| library/polytopes/crossing-fan | verified | 124 | 12 min 12 s | 1.01 | 1 | 0 |
| library/polytopes/crossing-facets | verified | 50 | 3 min 02 s | 0.78 | 1 | 0 |
| library/polytopes/crossing-extremes | verified | 121 | 17 min 09 s | 0.86 | 1 | 0 |
| library/polytopes/crossing-cuts | verified | 74 | 7 min 28 s | 0.86 | 1 | 0 |
| library/polytopes/crossing-count | verified | 162 | 15 min 43 s | 0.94 | 1 | 0 |
| library/polytopes/incidence-counts | verified | 108 | 5 min 56 s | 0.85 | 1 | 0 |
| library/polytopes/polytope-counting | verified | 133 | 8 min 19 s | 0.84 | 1 | 0 |
| library/polytopes/face-lines | verified | 88 | 2 min 26 s | 0.89 | 1 | 0 |
| library/polytopes/middle-vertices | verified | 80 | 5 min 36 s | 0.85 | 1 | 0 |
| library/polytopes/edge-stars | verified | 46 | 1 min 08 s | 0.81 | 1 | 0 |
| library/polytopes/regular-counts | verified | 105 | 1 min 57 s | 0.75 | 1 | 0 |
| library/polytopes/platonic-pairs | verified | 70 | 21 s | 0.16 | 1 | 0 |
| library/geometry/discrete-angles | verified | 884 | 11 min 56 s | 1.31 | 1 | 0 |
| library/geometry/winding-numbers | verified | 224 | 3 min 48 s | 1.03 | 1 | 0 |
| library/geometry/winding-segments | verified | 172 | 9 min 24 s | 1.2 | 1 | 0 |
| library/geometry/segment-clearance | verified | 53 | 1 min 38 s | 1.17 | 1 | 0 |
| library/geometry/winding-jumps | verified | 285 | 14 min 06 s | 1.62 | 1 | 0 |
| library/geometry/polygon-triangles | verified | 699 | 58 min 34 s | 1.8 | 1 | 0 |
| library/geometry/polygon-ranges | verified | 256 | 22 min 15 s | 1.26 | 1 | 0 |
| library/geometry/jordan-statement | verified | 326 | 35 min 23 s | 1.47 | 1 | 0 |
| library/geometry/jordan-ears | verified | 895 | 1 h 30 min | 1.94 | 1 | 0 |
| library/geometry/jordan-diagonals | verified | 1504 | 3 h 06 min | 2.2 | 1 | 0 |
| library/geometry/jordan-polygons | verified | 208 | 19 min 35 s | 2.42 | 1 | 0 |
| library/geometry/triangle-points | verified | 179 | 12 min 49 s | 0.89 | 1 | 0 |
| library/geometry/lattice-grids | verified | 171 | 2 min 30 s | 0.71 | 1 | 0 |
| library/geometry/lattice-edges | verified | 354 | 9 min 47 s | 0.98 | 1 | 0 |
| library/geometry/lattice-turns | verified | 84 | 5 min 03 s | 1.49 | 1 | 0 |
| library/geometry/lattice-counts | verified | 253 | 16 min 56 s | 1.74 | 1 | 0 |
| library/geometry/lattice-boxes | verified | 84 | 4 min 43 s | 1.36 | 1 | 0 |
| library/geometry/pick-areas | verified | 5 | 54 s | 2.26 | 1 | 0 |
| library/analysis/finite-plane-measure | verified | 56 | 4 min 24 s | 1.51 | 1 | 0 |
| library/analysis/clt-arithmetic | verified | 254 | 2 min 30 s | 1.85 | 1 | 0 |
| library/analysis/line-maps | verified | 2 | 2 s | 0.25 | 1 | 0 |
| library/analysis/level-continuity | verified | 8 | 4 s | 0.52 | 1 | 0 |
| library/analysis/composite-maps | verified | 15 | 16 s | 0.94 | 1 | 0 |
| library/analysis/borel-sets | verified | 258 | 5 min 56 s | 1.23 | 1 | 0 |
| library/analysis/smoothing-arithmetic | verified | 256 | 3 min 27 s | 1.05 | 1 | 0 |
| library/analysis/lindeberg-arithmetic | verified | 146 | 2 min 46 s | 1.62 | 1 | 0 |
| library/analysis/bounded-expectations | verified | 50 | 16 min 53 s | 2.15 | 1 | 0 |
| library/analysis/clt-algebra | verified | 109 | 20 s | 0.65 | 1 | 0 |
| library/analysis/finite-meets | verified | 41 | 19 s | 0.39 | 1 | 0 |
| library/analysis/laws | verified | 186 | 17 min 05 s | 1.51 | 1 | 0 |
| library/analysis/mutual-independence | verified | 323 | 56 min 52 s | 1.59 | 1 | 0 |
| library/analysis/quadratic-maps | verified | 45 | 1 min 15 s | 1.19 | 1 | 0 |
| library/analysis/test-maps | verified | 130 | 4 min 38 s | 0.72 | 1 | 0 |
| library/analysis/continuous-expectations | verified | 20 | 5 min 51 s | 2.08 | 1 | 0 |
| library/analysis/lindeberg-remainder | verified | 76 | 5 min 28 s | 0.83 | 1 | 0 |
| library/analysis/lindeberg-limit | verified | 80 | 12 min 04 s | 1.75 | 1 | 0 |
| library/analysis/lindeberg-step | verified | 175 | 1 h 05 min | 2.77 | 1 | 0 |
| library/analysis/clt-events | verified | 26 | 8 min 32 s | 2.39 | 1 | 0 |
| library/analysis/step-arithmetic | verified | 203 | 8 min 11 s | 0.63 | 1 | 0 |
| library/analysis/shift-maps | verified | 35 | 48 s | 0.8 | 1 | 0 |
| library/analysis/step-maps | verified | 286 | 32 min 26 s | 1.08 | 1 | 0 |
| library/analysis/step-pairs | verified | 24 | 9 min 20 s | 2.41 | 1 | 0 |
| library/analysis/gauss-function | verified | 104 | 1 min 08 s | 1.13 | 1 | 0 |
| library/analysis/gauss-algebra | verified | 166 | 23 min 41 s | 1.67 | 1 | 0 |
| library/analysis/interval-crops | verified | 44 | 33 s | 0.93 | 1 | 0 |
| library/analysis/lebesgue-line | verified | 38 | 3 min 30 s | 1.74 | 1 | 0 |
| library/analysis/line-integrals | verified | 129 | 23 min 00 s | 1.39 | 1 | 0 |
| library/analysis/gauss-density | verified | 71 | 25 min 04 s | 2.08 | 1 | 0 |
| library/analysis/stein-interval | verified | 71 | 5 min 32 s | 1.91 | 1 | 0 |
| library/analysis/smoothing-estimates | verified | 23 | 13 s | 0.7 | 1 | 0 |
| library/analysis/gauss-smoothing | verified | 181 | 59 min 54 s | 3.01 | 1 | 0 |
| library/analysis/gauss-steps | verified | 128 | 22 min 54 s | 3.02 | 1 | 0 |
| library/analysis/lindeberg-scales | verified | 64 | 30 s | 1.01 | 1 | 0 |
| library/analysis/lindeberg-choice | verified | 26 | 6 min 38 s | 2.06 | 1 | 0 |
| library/analysis/gauss-heat | verified | 172 | 33 min 55 s | 1.89 | 1 | 3 |
| library/analysis/heat-expectation | verified | 44 | 15 min 21 s | 2.3 | 1 | 1 |
| library/analysis/lindeberg-telescope | verified | 52 | 16 min 56 s | 5.3 | 1 | 0 |
| library/analysis/lindeberg-clt | verified | 14 | 8 min 45 s | 6.09 | 1 | 0 |
| library/analysis/clt-squeeze | verified | 27 | 20 min 55 s | 2.78 | 1 | 0 |
| library/analysis/standard-moments | verified | 41 | 10 min 49 s | 1.41 | 1 | 0 |
| library/analysis/clt-standard | verified | 162 | 45 min 56 s | 2.62 | 1 | 0 |
| library/analysis/unit-arc-integral | verified | 149 | 2 min 35 s | 1.16 | 1 | 0 |
| library/analysis/gauss-parameter | verified | 318 | 20 min 09 s | 1.49 | 1 | 0 |
| library/analysis/gauss-constant | verified | 106 | 13 min 04 s | 2.83 | 1 | 0 |
| library/logic/number-sequences | verified | 103 | 22 s | 0.17 | 1 | 0 |
| library/logic/generated-classes | verified | 115 | 40 s | 0.18 | 1 | 0 |
| library/logic/terms-and-formulas | verified | 140 | 51 s | 0.21 | 1 | 0 |
| library/logic/free-variables | verified | 149 | 1 min 44 s | 0.85 | 1 | 0 |
| library/logic/assignments | verified | 162 | 2 min 51 s | 0.65 | 1 | 0 |
| library/logic/satisfaction | verified | 130 | 1 min 16 s | 0.28 | 1 | 0 |
| library/logic/truth-lemmas | verified | 147 | 1 min 40 s | 0.32 | 1 | 0 |
| library/logic/predicate-calculus | verified | 42 | 44 s | 0.39 | 1 | 0 |
| library/logic/formal-proofs | verified | 110 | 4 min 13 s | 0.41 | 1 | 0 |
| library/logic/soundness | verified | 162 | 5 min 41 s | 0.51 | 1 | 0 |
| library/logic/peano-arithmetic | verified | 138 | 2 min 12 s | 1.24 | 1 | 0 |
| library/logic/finite-set-codes | verified | 137 | 33 s | 0.19 | 1 | 0 |
| library/logic/arithmetical-sets | verified | 159 | 2 min 53 s | 0.91 | 1 | 0 |
| library/logic/arithmetical-maps | verified | 254 | 4 min 37 s | 1.11 | 1 | 0 |
| library/logic/arithmetical-relations | verified | 97 | 1 min 17 s | 0.83 | 1 | 0 |
| library/logic/arithmetical-generation | verified | 221 | 4 min 37 s | 1.03 | 1 | 0 |
| library/logic/expressible-constructors | verified | 63 | 35 s | 1.12 | 1 | 0 |
| library/logic/arithmetical-syntax | verified | 279 | 6 min 43 s | 1.24 | 1 | 0 |
| library/logic/arithmetical-provability | verified | 502 | 13 min 04 s | 0.96 | 1 | 0 |
| library/logic/diagonal-sentences | verified | 76 | 46 s | 0.86 | 1 | 0 |
| library/set-theory/numerals | verified | 37 | 5 s | 0.21 | 1 | 0 |
| library/set-theory/finite-size | verified | 41 | 25 s | 0.24 | 1 | 0 |
| library/set-theory/covers | verified | 39 | 49 s | 0.21 | 1 | 0 |
| library/set-theory/countable-covers | verified | 109 | 2 min 02 s | 0.3 | 1 | 0 |
| library/set-theory/rankings | verified | 21 | 15 s | 0.13 | 1 | 0 |
| library/set-theory/end-extensions | verified | 142 | 45 s | 0.27 | 1 | 0 |
| library/set-theory/well-ordering-theorem | verified | 123 | 2 min 09 s | 0.63 | 1 | 0 |
| library/set-theory/condition-sets | verified | 24 | 22 s | 0.21 | 1 | 0 |
| library/set-theory/cohen-sets | verified | 166 | 4 min 39 s | 0.46 | 1 | 0 |
| library/set-theory/countable-rankings | verified | 56 | 1 min 10 s | 0.42 | 1 | 0 |
| library/set-theory/collapse-steps | verified | 7 | 12 s | 0.42 | 1 | 0 |
| library/set-theory/unions-of-sets | verified | 15 | 5 s | 0.09 | 1 | 0 |
| library/logic/set-formulas | verified | 66 | 50 s | 1.27 | 1 | 0 |
| library/logic/zermelo-fraenkel-axioms | verified | 0 | 2 s | 0.28 | 1 | 0 |
| library/forcing/conditions | verified | 124 | 1 min 56 s | 0.6 | 1 | 0 |
| library/forcing/names | verified | 18 | 17 s | 0.82 | 1 | 0 |
| library/forcing/name-equality | verified | 34 | 29 s | 0.74 | 1 | 0 |
| library/forcing/name-membership | verified | 86 | 1 min 25 s | 0.78 | 1 | 0 |
| library/forcing/names-from-properties | verified | 55 | 2 min 09 s | 0.77 | 1 | 0 |
| library/forcing/names-for-axioms | verified | 104 | 1 min 14 s | 0.76 | 1 | 0 |
| library/forcing/forcing-relation | verified | 145 | 8 min 38 s | 1.07 | 1 | 0 |
| library/forcing/forcing-laws | verified | 147 | 4 min 17 s | 0.8 | 1 | 0 |
| library/forcing/forcing-substitution | verified | 138 | 5 min 20 s | 0.64 | 1 | 0 |
| library/forcing/forced-quantifiers | verified | 54 | 1 min 15 s | 0.76 | 1 | 0 |
| library/forcing/valid-formulas | verified | 104 | 3 min 17 s | 0.5 | 1 | 0 |
| library/forcing/basic-axioms-forced | verified | 84 | 1 min 45 s | 0.84 | 1 | 0 |
| library/forcing/separation-forced | verified | 37 | 48 s | 0.88 | 1 | 0 |
| library/forcing/replacement-forced | verified | 93 | 3 min 06 s | 0.71 | 1 | 0 |
| library/forcing/number-names | verified | 152 | 2 min 44 s | 0.99 | 1 | 0 |
| library/forcing/numbers-name | verified | 10 | 13 s | 0.63 | 1 | 0 |
| library/forcing/infinity-forced | verified | 186 | 7 min 35 s | 0.92 | 1 | 0 |
| library/forcing/names-for-choice | verified | 80 | 3 min 03 s | 0.72 | 1 | 0 |
| library/forcing/choice-forced | verified | 86 | 4 min 09 s | 1.02 | 1 | 0 |
| library/forcing/pair-names | verified | 100 | 51 s | 0.73 | 1 | 0 |
| library/logic/continuum-formulas | verified | 4 | 1 min 53 s | 0.26 | 1 | 0 |
| library/forcing/cover-names | verified | 35 | 26 s | 0.5 | 1 | 0 |
| library/forcing/pair-formulas-forced | verified | 108 | 4 min 58 s | 1.0 | 1 | 0 |
| library/forcing/cover-formulas-forced | verified | 108 | 2 min 32 s | 0.84 | 1 | 0 |
| library/forcing/continuum-names | verified | 48 | 1 min 39 s | 0.83 | 1 | 0 |
| library/forcing/least-inductive | verified | 31 | 58 s | 0.94 | 1 | 0 |
| library/forcing/continuum-hypothesis-forced | verified | 130 | 5 min 56 s | 0.88 | 1 | 0 |
| library/forcing/cohen-reals | verified | 128 | 9 min 22 s | 1.27 | 1 | 0 |
| library/forcing/cohen-covering | verified | 98 | 4 min 09 s | 1.15 | 1 | 0 |
| library/forcing/cohen-continuum | verified | 141 | 5 min 46 s | 0.9 | 1 | 0 |
| library/forcing/collapse-reals | verified | 84 | 4 min 37 s | 1.4 | 1 | 0 |
| library/forcing/collapse-countable | verified | 73 | 3 min 52 s | 0.97 | 1 | 0 |
| library/forcing/collapse-map | verified | 154 | 7 min 36 s | 1.06 | 1 | 0 |
| library/forcing/collapse-continuum | verified | 19 | 39 s | 1.04 | 1 | 0 |
| library/forcing/isolated-condition | verified | 213 | 9 min 16 s | 0.9 | 1 | 0 |
| library/logic/set-theory-calculus | verified | 76 | 2 min 15 s | 0.71 | 1 | 0 |
| library/forcing/zfc-forced | verified | 35 | 4 min 18 s | 1.68 | 1 | 0 |
| library/set-theory/covers-and-bijections | verified | 46 | 16 s | 0.42 | 1 | 0 |
| theorems/013-polyhedron-formula | verified | 47 | 1 min 34 s | 1.03 | 1 | 0 |
| theorems/021-greens-theorem | verified | 60 | 25 min 38 s | 3.83 | 1 | 0 |
| theorems/021a-greens-theorem-for-cells | verified | 31 | 47 min 37 s | 7.39 | 1 | 0 |
| theorems/022-non-denumerability-of-the-continuum | verified | 177 | 1 min 24 s | 0.26 | 1 | 0 |
| theorems/023-pythagorean-triples | verified | 247 | 51 s | 0.29 | 1 | 0 |
| theorems/024-undecidability-of-the-continuum-hypothesis | verified | 34 | 1 min 30 s | 1.3 | 1 | 0 |
| theorems/025-schroeder-bernstein | verified | 91 | 29 s | 0.09 | 1 | 0 |
| theorems/026-leibniz-series | verified | 421 | 3 min 49 s | 0.85 | 1 | 0 |
| theorems/027-sum-of-angles-of-a-triangle | verified | 193 | 5 min 03 s | 1.1 | 1 | 0 |
| theorems/028-pascals-hexagon-theorem | verified | 316 | 4 min 56 s | 1.07 | 1 | 0 |
| theorems/029-feuerbachs-theorem | verified | 127 | 2 min 19 s | 1.18 | 1 | 0 |
| theorems/031-ramseys-theorem | verified | 171 | 1 min 11 s | 0.25 | 1 | 0 |
| theorems/032-four-color-theorem | verified | 4 | 1 min 38 s | 2.03 | 1 | 0 |
| theorems/034-divergence-of-the-harmonic-series | verified | 103 | 11 s | 0.23 | 1 | 0 |
| theorems/035-taylors-theorem | verified | 106 | 2 min 21 s | 0.47 | 1 | 0 |
| theorems/036-brouwers-fixed-point-theorem | verified | 11 | 1 min 10 s | 1.12 | 1 | 0 |
| theorems/036a-brouwer-in-the-plane | verified | 9 | 54 s | 0.85 | 1 | 0 |
| theorems/037-solution-of-a-cubic | verified | 62 | 11 s | 0.24 | 1 | 0 |
| theorems/038-arithmetic-geometric-mean | verified | 158 | 57 s | 0.46 | 1 | 0 |
| theorems/039-pells-equation | verified | 755 | 6 min 38 s | 0.91 | 1 | 0 |
| theorems/040-minkowskis-fundamental-theorem | verified | 5 | 1 min 33 s | 3.67 | 1 | 0 |
| theorems/041-puiseuxs-theorem | verified | 63 | 2 min 04 s | 1.19 | 1 | 0 |
| theorems/042-reciprocals-of-triangular-numbers | verified | 71 | 38 s | 0.24 | 1 | 0 |
| theorems/043-isoperimetric-theorem | verified | 126 | 26 min 17 s | 2.15 | 1 | 0 |
| theorems/043a-isoperimetric-regions | verified | 105 | 38 min 24 s | 8.24 | 1 | 0 |
| theorems/044-binomial-theorem | verified | 146 | 35 s | 0.3 | 1 | 0 |
| theorems/045-partition-theorem | verified | 512 | 2 min 07 s | 2.37 | 1 | 0 |
| theorems/046-solution-of-a-quartic | verified | 106 | 25 s | 0.27 | 1 | 0 |
| theorems/047-central-limit-theorem | verified | 54 | 49 min 31 s | 7.41 | 1 | 0 |
| theorems/048-dirichlets-theorem | verified | 206 | 15 min 41 s | 4.61 | 1 | 0 |
| theorems/049-cayley-hamilton | verified | 249 | 1 min 14 s | 1.04 | 1 | 0 |
| theorems/050-platonic-solids | verified | 21 | 25 s | 0.93 | 1 | 0 |
| theorems/051-wilsons-theorem | verified | 120 | 19 s | 0.25 | 1 | 0 |
| theorems/052-number-of-subsets | verified | 112 | 1 min 39 s | 0.24 | 1 | 0 |
| theorems/053-pi-is-transcendental | verified | 72 | 2 min 28 s | 2.01 | 1 | 0 |
| theorems/054-koenigsberg-bridges | verified | 231 | 3 min 37 s | 0.53 | 1 | 0 |
| theorems/055-product-of-segments-of-chords | verified | 34 | 23 s | 0.8 | 1 | 0 |
| theorems/056-hermite-lindemann | verified | 37 | 3 min 04 s | 1.7 | 1 | 0 |
| theorems/057-herons-formula | verified | 184 | 1 min 55 s | 0.81 | 1 | 0 |
| theorems/057b-area-of-a-triangle | verified | 28 | 12 min 36 s | 4.22 | 1 | 0 |
| theorems/057c-heron-formula-for-the-area | verified | 4 | 3 min 24 s | 4.64 | 1 | 0 |
| theorems/058-number-of-combinations | verified | 173 | 3 min 56 s | 0.23 | 1 | 0 |
| theorems/059-laws-of-large-numbers | verified | 15 | 1 min 47 s | 1.47 | 1 | 0 |
| theorems/060-bezout | verified | 27 | 7 s | 0.18 | 1 | 0 |
| theorems/061-theorem-of-ceva | verified | 294 | 2 min 34 s | 0.59 | 1 | 0 |
| theorems/062-fair-games-theorem | verified | 3 | 17 s | 0.89 | 1 | 0 |
| theorems/063-cantors-theorem | verified | 29 | 4 s | 0.09 | 1 | 0 |
| theorems/064-lhopitals-rule | verified | 232 | 4 min 37 s | 0.88 | 1 | 0 |
| theorems/065-isosceles-triangle | verified | 181 | 1 min 37 s | 0.8 | 1 | 0 |
| theorems/066-geometric-series | verified | 93 | 31 s | 0.25 | 1 | 0 |
| theorems/067-e-is-transcendental | verified | 396 | 4 min 03 s | 0.99 | 1 | 0 |
| theorems/068-arithmetic-series | verified | 61 | 14 s | 0.19 | 1 | 0 |
| theorems/069-gcd-algorithm | verified | 24 | 14 s | 0.18 | 1 | 0 |
| theorems/070-perfect-number-theorem | verified | 168 | 31 s | 0.32 | 1 | 0 |
| theorems/071-order-of-a-subgroup | verified | 71 | 12 s | 0.18 | 1 | 0 |
| theorems/072-sylow | verified | 67 | 56 s | 0.61 | 1 | 0 |
| theorems/073-ascending-or-descending-sequences | verified | 211 | 2 min 44 s | 0.27 | 1 | 0 |
| theorems/074-mathematical-induction | verified | 29 | 4 s | 0.17 | 1 | 0 |
| theorems/075-mean-value-theorem | verified | 113 | 41 s | 0.26 | 1 | 0 |
| theorems/076-fourier-series | verified | 164 | 3 min 57 s | 1.6 | 1 | 0 |
| theorems/077-sum-of-kth-powers | verified | 162 | 25 s | 0.28 | 1 | 0 |
| theorems/078-cauchy-schwarz | verified | 132 | 57 s | 0.49 | 1 | 0 |
| theorems/079-intermediate-value-theorem | verified | 105 | 42 s | 0.21 | 1 | 0 |
| theorems/080-fundamental-theorem-of-arithmetic | verified | 151 | 37 s | 0.29 | 1 | 0 |
| theorems/083-friendship-theorem | verified | 914 | 19 min 49 s | 1.15 | 1 | 0 |
| theorems/084-morleys-theorem | verified | 197 | 6 min 54 s | 1.99 | 1 | 0 |
| theorems/085-divisibility-by-3-rule | verified | 72 | 16 s | 0.23 | 1 | 0 |
| theorems/086-lebesgue-measure-and-integration | verified | 24 | 3 min 07 s | 2.12 | 1 | 0 |
| theorems/086b-lebesgue-invariance-and-continuous-maps | verified | 6 | 1 min 30 s | 1.9 | 1 | 0 |
| theorems/087-desargues-theorem | verified | 149 | 58 s | 0.34 | 1 | 0 |
| theorems/088-derangements-formula | verified | 411 | 9 min 17 s | 0.38 | 1 | 0 |
| theorems/089-factor-and-remainder-theorems | verified | 84 | 20 s | 0.24 | 1 | 0 |
| theorems/090-stirlings-formula | verified | 581 | 6 min 22 s | 1.55 | 1 | 0 |
| theorems/091-triangle-inequality | verified | 45 | 9 s | 0.22 | 1 | 0 |
| theorems/092a-lebesgue-area-content | verified | 95 | 24 min 08 s | 5.57 | 1 | 0 |
| theorems/092-picks-theorem | verified | 7 | 5 min 44 s | 6.93 | 1 | 0 |
| theorems/093-birthday-problem | verified | 59 | 24 s | 0.32 | 1 | 0 |
| theorems/030-ballot-problem | verified | 401 | 4 min 37 s | 0.41 | 1 | 0 |
| theorems/081-divergence-of-the-prime-reciprocal-series | verified | 464 | 5 min 18 s | 1.12 | 1 | 0 |
| theorems/082-dissection-of-cubes | verified | 293 | 6 min 51 s | 0.39 | 1 | 0 |
| theorems/094-law-of-cosines | verified | 159 | 1 min 09 s | 0.87 | 1 | 0 |
| theorems/095-ptolemys-theorem | verified | 260 | 5 min 19 s | 1.24 | 1 | 0 |
| theorems/096-inclusion-exclusion | verified | 398 | 2 min 13 s | 0.32 | 1 | 0 |
| theorems/097-cramers-rule | verified | 124 | 30 s | 0.86 | 1 | 0 |
| theorems/098-bertrands-postulate | verified | 716 | 2 min 37 s | 0.78 | 1 | 0 |
| theorems/099-buffon-needle-problem | verified | 171 | 8 min 07 s | 0.88 | 1 | 0 |
| theorems/099a-buffon-crossing-band | verified | 59 | 11 min 08 s | 2.56 | 1 | 0 |
| theorems/099b-buffon-needle-probability | verified | 31 | 11 min 24 s | 2.49 | 1 | 0 |
| theorems/099c-buffon-long-needle-integral | verified | 218 | 14 min 55 s | 1.81 | 1 | 0 |
| theorems/099d-buffon-long-needle-probability | verified | 5 | 7 min 00 s | 4.44 | 1 | 0 |
| theorems/100-descartes-rule-of-signs | verified | 1284 | 6 min 39 s | 1.0 | 1 | 0 |
| definition-check/026-leibniz-series | verified | 4 | 12 s | 0.98 | 1 | 0 |
| definition-check/039-pells-equation | verified | 4 | 6 s | 0.51 | 1 | 0 |
| definition-check/045-partition-theorem | verified | 14 | 10 s | 1.27 | 1 | 0 |
| definition-check/048-dirichlets-theorem | verified | 8 | 1 min 55 s | 3.01 | 1 | 0 |
| definition-check/069-gcd-algorithm | verified | 4 | 1 s | 0.21 | 1 | 0 |
| definition-check/076-fourier-series | verified | 4 | 20 s | 1.25 | 1 | 0 |
| definition-check/077-sum-of-kth-powers | verified | 2 | 3 s | 0.23 | 1 | 0 |
| definition-check/088-derangements-formula | verified | 18 | 23 s | 0.95 | 1 | 0 |
| definition-check/094-law-of-cosines | verified | 5 | 13 s | 0.85 | 1 | 0 |
| definition-check/095-ptolemys-theorem | verified | 1 | 12 s | 1.03 | 1 | 0 |
| definition-check/adjugate | verified | 2 | 7 s | 0.91 | 1 | 0 |
| definition-check/approaches | verified | 20 | 1 min 30 s | 0.26 | 1 | 0 |
| definition-check/arc-functions | verified | 2 | 9 s | 0.89 | 1 | 0 |
| definition-check/assignments | verified | 4 | 4 s | 0.24 | 1 | 0 |
| definition-check/binomial-coefficients | verified | 3 | 1 s | 0.17 | 1 | 0 |
| definition-check/borel-sets | verified | 3 | 29 s | 1.05 | 1 | 0 |
| definition-check/brouwer-reduction | verified | 3 | 10 s | 1.45 | 1 | 0 |
| definition-check/cantor-pairing | verified | 7 | 1 s | 0.21 | 1 | 0 |
| definition-check/cardinality | verified | 2 | 1 s | 0.16 | 1 | 0 |
| definition-check/centred-maps | verified | 3 | 26 s | 1.69 | 1 | 0 |
| definition-check/centred-trains | verified | 3 | 42 s | 1.6 | 1 | 0 |
| definition-check/character-mertens | verified | 13 | 8 min 53 s | 5.5 | 1 | 0 |
| definition-check/character-sums | verified | 25 | 1 min 35 s | 1.28 | 1 | 0 |
| definition-check/character-totals | verified | 8 | 2 min 25 s | 3.82 | 1 | 0 |
| definition-check/characters | verified | 10 | 1 min 16 s | 1.47 | 1 | 0 |
| definition-check/chebyshev-functions | verified | 17 | 1 min 09 s | 3.58 | 1 | 0 |
| definition-check/cohen-reals | verified | 2 | 7 s | 0.43 | 1 | 0 |
| definition-check/collapse-map | verified | 2 | 8 s | 0.49 | 1 | 0 |
| definition-check/complex-modulus | verified | 3 | 6 s | 0.71 | 1 | 0 |
| definition-check/complex-numbers | verified | 5 | 2 s | 0.22 | 1 | 0 |
| definition-check/complex-polynomials | verified | 6 | 3 s | 0.43 | 1 | 0 |
| definition-check/complex-series-derivatives | verified | 3 | 8 s | 0.58 | 1 | 0 |
| definition-check/complex-series-ring | verified | 3 | 22 s | 0.95 | 1 | 0 |
| definition-check/complex-series | verified | 10 | 59 s | 1.19 | 1 | 0 |
| definition-check/complex-sums | verified | 24 | 20 s | 0.94 | 1 | 0 |
| definition-check/composite-maps | verified | 3 | 13 s | 0.78 | 1 | 0 |
| definition-check/conditions | verified | 6 | 4 s | 0.24 | 1 | 0 |
| definition-check/conics | verified | 1 | 5 s | 0.75 | 1 | 0 |
| definition-check/continuous-minima | verified | 8 | 3 s | 0.26 | 1 | 0 |
| definition-check/continuum-formulas | verified | 40 | 7 s | 0.28 | 1 | 0 |
| definition-check/continuum-hypothesis-forced | verified | 4 | 14 s | 0.58 | 1 | 0 |
| definition-check/continuum-names | verified | 2 | 5 s | 0.29 | 1 | 0 |
| definition-check/convolution | verified | 3 | 19 s | 1.37 | 1 | 0 |
| definition-check/counting-maps | verified | 26 | 23 s | 0.99 | 1 | 0 |
| definition-check/cover-formulas-forced | verified | 4 | 10 s | 0.53 | 1 | 0 |
| definition-check/cube-fixed-points | verified | 6 | 8 s | 1.21 | 1 | 0 |
| definition-check/dampers | verified | 3 | 28 s | 0.83 | 1 | 0 |
| definition-check/determinant-columns | verified | 3 | 4 s | 0.48 | 1 | 0 |
| definition-check/determinant-rows | verified | 10 | 21 s | 0.81 | 1 | 0 |
| definition-check/determinants | verified | 4 | 5 s | 0.31 | 1 | 0 |
| definition-check/discrete-angles | verified | 1 | 2 s | 0.2 | 1 | 0 |
| definition-check/divisor-sums | verified | 2 | 2 s | 0.26 | 1 | 0 |
| definition-check/dominated-convergence | verified | 9 | 37 s | 1.21 | 1 | 0 |
| definition-check/double-sums | verified | 30 | 49 s | 0.23 | 1 | 0 |
| definition-check/dynkin-systems | verified | 4 | 3 s | 0.19 | 1 | 0 |
| definition-check/elementary-functions | verified | 45 | 28 s | 1.27 | 1 | 0 |
| definition-check/even-enumeration | verified | 2 | 4 s | 0.29 | 1 | 0 |
| definition-check/even-floors | verified | 47 | 5 s | 0.2 | 1 | 0 |
| definition-check/exponential-series | verified | 3 | 3 s | 0.25 | 1 | 0 |
| definition-check/extended-numbers | verified | 6 | 3 s | 0.25 | 1 | 0 |
| definition-check/fatou | verified | 5 | 13 s | 0.71 | 1 | 0 |
| definition-check/field-symmetries | verified | 1 | 13 s | 1.06 | 1 | 0 |
| definition-check/finite-meets | verified | 4 | 8 s | 0.33 | 1 | 0 |
| definition-check/finite-plane-measure | verified | 3 | 1 min 22 s | 1.6 | 1 | 0 |
| definition-check/finite-size | verified | 2 | 2 s | 0.25 | 1 | 0 |
| definition-check/floor-weights | verified | 20 | 32 s | 1.44 | 1 | 0 |
| definition-check/floors | verified | 5 | 1 s | 0.15 | 1 | 0 |
| definition-check/forcing-relation | verified | 8 | 6 s | 0.31 | 1 | 0 |
| definition-check/formal-exponentials | verified | 2 | 9 s | 0.74 | 1 | 0 |
| definition-check/fubini | verified | 3 | 1 min 10 s | 1.82 | 1 | 0 |
| definition-check/gauss-function | verified | 16 | 19 s | 1.03 | 1 | 0 |
| definition-check/gauss-heat | verified | 3 | 2 min 20 s | 2.2 | 1 | 0 |
| definition-check/gauss-parameter | verified | 3 | 41 s | 1.44 | 1 | 0 |
| definition-check/gauss-smoothing | verified | 3 | 2 min 24 s | 2.1 | 1 | 0 |
| definition-check/generated-outer-measures | verified | 7 | 1 min 29 s | 0.79 | 1 | 0 |
| definition-check/graph-bands | verified | 11 | 52 s | 1.13 | 1 | 0 |
| definition-check/graph-regions | verified | 6 | 38 s | 1.57 | 1 | 0 |
| definition-check/half-open-intervals | verified | 4 | 22 s | 1.03 | 1 | 0 |
| definition-check/harmonic-sums | verified | 10 | 16 s | 1.29 | 1 | 0 |
| definition-check/hyperbola-sums | verified | 68 | 1 min 17 s | 1.32 | 1 | 0 |
| definition-check/images | verified | 12 | 20 s | 0.24 | 1 | 0 |
| definition-check/independence | verified | 3 | 19 s | 0.84 | 1 | 0 |
| definition-check/index-counting | verified | 8 | 5 s | 0.29 | 1 | 0 |
| definition-check/inner-products | verified | 7 | 28 s | 1.0 | 1 | 0 |
| definition-check/integer-points | verified | 2 | 16 s | 0.94 | 1 | 0 |
| definition-check/integral-additivity | verified | 3 | 13 s | 0.98 | 1 | 0 |
| definition-check/integral-scaling | verified | 6 | 14 s | 0.95 | 1 | 0 |
| definition-check/integral-sigma-additivity | verified | 3 | 9 s | 0.79 | 1 | 0 |
| definition-check/integral | verified | 9 | 7 s | 0.5 | 1 | 0 |
| definition-check/integrals-over-sets | verified | 3 | 10 s | 0.94 | 1 | 0 |
| definition-check/integration | verified | 14 | 12 s | 0.29 | 1 | 0 |
| definition-check/interval-crops | verified | 9 | 10 s | 1.01 | 1 | 0 |
| definition-check/interval-measure | verified | 6 | 17 s | 1.29 | 1 | 0 |
| definition-check/jordan-statement | verified | 6 | 18 s | 1.22 | 1 | 0 |
| definition-check/klein-points | verified | 22 | 9 s | 1.62 | 1 | 0 |
| definition-check/kuhn-boundary | verified | 1 | 10 s | 0.98 | 1 | 0 |
| definition-check/kuhn-faces | verified | 12 | 2 min 44 s | 0.79 | 1 | 0 |
| definition-check/kuhn-pairings | verified | 15 | 2 min 09 s | 0.98 | 1 | 0 |
| definition-check/kuhn-plane | verified | 6 | 4 s | 0.27 | 1 | 0 |
| definition-check/kuhn-simplices | verified | 18 | 8 s | 0.57 | 1 | 0 |
| definition-check/l-values | verified | 26 | 3 min 46 s | 3.28 | 1 | 0 |
| definition-check/laplace-values | verified | 4 | 5 s | 0.46 | 1 | 0 |
| definition-check/lattice-collisions | verified | 11 | 24 s | 1.23 | 1 | 0 |
| definition-check/lattice-counts | verified | 30 | 1 min 24 s | 1.4 | 1 | 0 |
| definition-check/lattice-edges | verified | 4 | 22 s | 1.16 | 1 | 0 |
| definition-check/lattice-grids | verified | 16 | 8 s | 0.88 | 1 | 0 |
| definition-check/lattice-pieces | verified | 3 | 7 s | 0.39 | 1 | 0 |
| definition-check/lattice-turns | verified | 3 | 18 s | 1.53 | 1 | 0 |
| definition-check/laws | verified | 3 | 1 min 12 s | 1.25 | 1 | 0 |
| definition-check/layer-refinement | verified | 3 | 8 s | 0.93 | 1 | 0 |
| definition-check/lebesgue-exhaustion | verified | 3 | 12 s | 0.76 | 1 | 0 |
| definition-check/lebesgue-invariance | verified | 3 | 25 s | 1.09 | 1 | 0 |
| definition-check/lebesgue-measure | verified | 10 | 9 s | 0.8 | 1 | 0 |
| definition-check/lebesgue-n | verified | 9 | 1 min 43 s | 3.45 | 1 | 0 |
| definition-check/lindeberg-limit | verified | 3 | 1 min 12 s | 1.85 | 1 | 0 |
| definition-check/lindeberg-remainder | verified | 6 | 15 s | 1.12 | 1 | 0 |
| definition-check/lindeberg-scales | verified | 3 | 7 s | 0.51 | 1 | 0 |
| definition-check/linear-factors | verified | 3 | 10 s | 0.73 | 1 | 0 |
| definition-check/lines | verified | 2 | 6 s | 0.21 | 1 | 0 |
| definition-check/liouville-constant | verified | 8 | 5 s | 0.26 | 1 | 0 |
| definition-check/log-sums | verified | 6 | 16 s | 1.09 | 1 | 0 |
| definition-check/logarithm | verified | 1 | 11 s | 1.01 | 1 | 0 |
| definition-check/mangoldt | verified | 3 | 38 s | 3.08 | 1 | 0 |
| definition-check/map-sections | verified | 15 | 37 s | 1.21 | 1 | 0 |
| definition-check/map-series | verified | 22 | 29 s | 1.02 | 1 | 0 |
| definition-check/matrices | verified | 14 | 52 s | 1.48 | 1 | 0 |
| definition-check/matrix-polynomials | verified | 5 | 7 s | 0.45 | 1 | 0 |
| definition-check/measurable-limits | verified | 15 | 20 s | 0.78 | 1 | 0 |
| definition-check/measurable-products | verified | 4 | 18 s | 0.94 | 1 | 0 |
| definition-check/measurable-sums | verified | 3 | 11 s | 0.78 | 1 | 0 |
| definition-check/measures | verified | 3 | 5 s | 0.33 | 1 | 0 |
| definition-check/mertens | verified | 9 | 1 min 55 s | 3.28 | 1 | 0 |
| definition-check/moebius | verified | 20 | 33 s | 2.78 | 1 | 0 |
| definition-check/nearest-points | verified | 6 | 8 s | 0.99 | 1 | 0 |
| definition-check/number-names | verified | 6 | 5 s | 0.29 | 1 | 0 |
| definition-check/number-sequences | verified | 4 | 6 s | 0.15 | 1 | 0 |
| definition-check/numbers-name | verified | 2 | 5 s | 0.33 | 1 | 0 |
| definition-check/numerals | verified | 6 | 2 s | 0.17 | 1 | 0 |
| definition-check/open-sets | verified | 2 | 14 s | 0.95 | 1 | 0 |
| definition-check/optional-stopping | verified | 6 | 15 s | 0.79 | 1 | 0 |
| definition-check/orthogonality | verified | 4 | 1 min 22 s | 1.27 | 1 | 0 |
| definition-check/outer-measures | verified | 7 | 24 s | 1.06 | 1 | 0 |
| definition-check/pair-counting | verified | 8 | 3 s | 0.37 | 1 | 0 |
| definition-check/pair-names | verified | 4 | 3 s | 0.24 | 1 | 0 |
| definition-check/paired-maps | verified | 8 | 7 s | 0.23 | 1 | 0 |
| definition-check/pairing | verified | 2 | 2 s | 0.25 | 1 | 0 |
| definition-check/partial-sum-maps | verified | 6 | 33 s | 1.43 | 1 | 0 |
| definition-check/partial-summation | verified | 24 | 37 s | 1.49 | 1 | 0 |
| definition-check/phase-maps | verified | 7 | 1 min 05 s | 0.33 | 1 | 0 |
| definition-check/pi | verified | 8 | 8 s | 0.62 | 1 | 0 |
| definition-check/planar-maps | verified | 15 | 1 min 30 s | 1.2 | 1 | 0 |
| definition-check/planar-restrictions | verified | 3 | 9 s | 0.86 | 1 | 0 |
| definition-check/plane-swap | verified | 5 | 3 s | 0.15 | 1 | 0 |
| definition-check/plane | verified | 4 | 10 s | 0.15 | 1 | 0 |
| definition-check/pnt-limits | verified | 9 | 59 s | 3.51 | 1 | 0 |
| definition-check/polynomial-products | verified | 1 | 3 s | 0.31 | 1 | 0 |
| definition-check/polynomials | verified | 6 | 2 s | 0.19 | 1 | 0 |
| definition-check/prime-exponents | verified | 28 | 56 s | 2.69 | 1 | 0 |
| definition-check/prime-power-sums | verified | 9 | 18 s | 1.43 | 1 | 0 |
| definition-check/prime-power-tails | verified | 14 | 2 min 06 s | 3.17 | 1 | 1 |
| definition-check/principal-character | verified | 12 | 2 min 53 s | 2.67 | 1 | 0 |
| definition-check/probability | verified | 18 | 2 s | 0.19 | 1 | 0 |
| definition-check/product-measure | verified | 3 | 30 s | 1.39 | 1 | 0 |
| definition-check/puiseux-field | verified | 10 | 20 s | 0.75 | 1 | 0 |
| definition-check/puiseux-polynomials | verified | 2 | 1 min 02 s | 1.06 | 1 | 0 |
| definition-check/puiseux-series | verified | 4 | 16 s | 0.78 | 1 | 0 |
| definition-check/pulled-measures | verified | 3 | 16 s | 3.24 | 1 | 0 |
| definition-check/quadratic-maps | verified | 8 | 7 s | 0.61 | 1 | 0 |
| definition-check/quadratic-residues | verified | 1 | 5 s | 0.35 | 1 | 0 |
| definition-check/real-characters | verified | 7 | 2 min 20 s | 2.51 | 1 | 0 |
| definition-check/real-nonvanishing | verified | 14 | 4 min 03 s | 2.95 | 1 | 0 |
| definition-check/real-products | verified | 8 | 32 s | 1.68 | 1 | 0 |
| definition-check/rectangle-gauge | verified | 9 | 25 s | 0.83 | 1 | 0 |
| definition-check/rectangles | verified | 20 | 32 s | 0.97 | 1 | 0 |
| definition-check/remainder-algebra | verified | 16 | 5 s | 0.8 | 1 | 0 |
| definition-check/residue-mertens | verified | 36 | 5 min 46 s | 5.91 | 1 | 0 |
| definition-check/residues | verified | 2 | 17 s | 0.29 | 1 | 0 |
| definition-check/root-sums | verified | 8 | 20 s | 0.82 | 1 | 0 |
| definition-check/roots | verified | 9 | 5 s | 0.41 | 1 | 0 |
| definition-check/section-integrals | verified | 3 | 41 s | 1.34 | 1 | 0 |
| definition-check/section-maps | verified | 7 | 30 s | 1.05 | 1 | 0 |
| definition-check/sections | verified | 4 | 17 s | 0.79 | 1 | 0 |
| definition-check/selberg-inner | verified | 16 | 2 min 22 s | 3.28 | 1 | 0 |
| definition-check/series-ladders | verified | 8 | 14 s | 0.67 | 1 | 0 |
| definition-check/series-polynomials | verified | 15 | 25 s | 0.75 | 1 | 0 |
| definition-check/series-rearrangement | verified | 17 | 21 s | 0.88 | 1 | 0 |
| definition-check/series-shifts | verified | 6 | 18 s | 0.56 | 1 | 0 |
| definition-check/series-substitution | verified | 11 | 20 s | 0.95 | 1 | 0 |
| definition-check/set-formulas | verified | 18 | 9 s | 0.22 | 1 | 0 |
| definition-check/set-sums | verified | 2 | 3 s | 0.19 | 1 | 0 |
| definition-check/shift-maps | verified | 6 | 15 s | 1.03 | 1 | 0 |
| definition-check/sigma-algebras | verified | 4 | 2 s | 0.15 | 1 | 0 |
| definition-check/signed-arithmetic | verified | 15 | 50 s | 0.88 | 1 | 0 |
| definition-check/signed-integrals | verified | 9 | 28 s | 1.05 | 1 | 0 |
| definition-check/signed-maps | verified | 8 | 14 s | 0.82 | 1 | 0 |
| definition-check/sine-waves | verified | 32 | 1 min 11 s | 1.16 | 1 | 0 |
| definition-check/small-values-algebra | verified | 8 | 29 s | 1.54 | 1 | 0 |
| definition-check/space-vectors | verified | 14 | 7 s | 0.18 | 1 | 0 |
| definition-check/square-sums | verified | 2 | 8 s | 0.63 | 1 | 0 |
| definition-check/staircases | verified | 12 | 13 s | 0.75 | 1 | 0 |
| definition-check/stein-interval | verified | 6 | 57 s | 1.69 | 1 | 0 |
| definition-check/step-maps | verified | 15 | 22 s | 0.91 | 1 | 0 |
| definition-check/stochastic-independence | verified | 6 | 25 s | 0.88 | 1 | 0 |
| definition-check/stopping-times | verified | 11 | 18 s | 0.87 | 1 | 0 |
| definition-check/sum-tails | verified | 3 | 21 s | 1.82 | 1 | 0 |
| definition-check/sums-and-powers | verified | 9 | 2 s | 0.17 | 1 | 0 |
| definition-check/tatuzawa-iseki | verified | 9 | 54 s | 4.0 | 1 | 0 |
| definition-check/taylor-families | verified | 6 | 19 s | 0.95 | 1 | 0 |
| definition-check/trace-measures | verified | 3 | 8 s | 0.5 | 1 | 0 |
| definition-check/triangle-sections | verified | 12 | 11 s | 0.89 | 1 | 0 |
| definition-check/tuple-sequences | verified | 6 | 14 s | 0.9 | 1 | 0 |
| definition-check/tuple-splitting | verified | 16 | 23 s | 1.27 | 1 | 0 |
| definition-check/tuple-sums | verified | 16 | 6 s | 0.35 | 1 | 0 |
| definition-check/tuple-translations | verified | 8 | 9 s | 0.26 | 1 | 0 |
| definition-check/tuples | verified | 12 | 33 s | 0.31 | 1 | 0 |
| definition-check/uniform-distributions | verified | 8 | 21 s | 0.93 | 1 | 0 |
| definition-check/unit-arc-integral | verified | 6 | 18 s | 0.9 | 1 | 0 |
| definition-check/unit-mass | verified | 7 | 29 s | 0.86 | 1 | 0 |
| definition-check/variance | verified | 14 | 18 s | 0.71 | 1 | 0 |
| definition-check/wallis-integrals | verified | 3 | 12 s | 0.96 | 1 | 0 |
| definition-check/weighted-cosine-integrals | verified | 1 | 13 s | 1.16 | 1 | 0 |
| definition-check/weighted-covers | verified | 6 | 21 s | 0.88 | 1 | 0 |
| definition-check/weighted-sums | verified | 8 | 25 s | 1.46 | 1 | 0 |
| definition-check/winding-numbers | verified | 3 | 5 s | 0.82 | 1 | 0 |
| definition-check/zermelo-fraenkel-axioms | verified | 36 | 3 s | 0.29 | 1 | 0 |
