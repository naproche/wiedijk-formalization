# Wiedijk theorems in Naproche

Formalizations of 87 theorems
from Freek Wiedijk's list "Formalizing 100 Theorems"
(<https://www.cs.ru.nl/~freek/100/>), in ForTheL (LaTeX dialect), based on
a library of preliminaries from various areas, all checked by
the Naproche of Isabelle 2026.

The checked theorem files (`theorem number and name.ftl.pdf`) together
with a pdf typeset version are in the folder `theorems` and are listed in the
subsequent table.

The preliminaries library in `library` is catalogued by mathematical area in
`pdf/library-catalogue.pdf`: every
library file with its contents, its numbers of definitions, results and
proof goals, the theorems that use it, and a classification as general
material, a standard topic developed for one theorem, or proof-specific
premises.


## The theorems

**Status:** eighty-seven theorems, all proof-checked.

In `pdf/lean-comparison.pdf`, the formal theorem statements are compared with Lean formalizations of
the same theorems: for each theorem
the ForTheL statement and the definitions it uses, copied verbatim from the
sources, next to the Lean statement; which statements are the full theorem, and
which are more or less general than in Lean.

| # | theorem | file |
|---|---|---|
| 1 | The irrationality of the square root of 2 (stated with the square root of the library) | `theorems/001-irrationality-of-sqrt-2` |
| 2 | The fundamental theorem of algebra (a polynomial c(0) + c(1) z + ... + c(n) z^n with complex coefficients, n >= 1 and c(n) != 0 has a complex root; Argand's proof) | `theorems/002-fundamental-theorem-of-algebra` |
| 3 | The denumerability of the rational numbers | `theorems/003-denumerability-of-the-rationals` |
| 4 | The Pythagorean theorem (coordinate form) | `theorems/004-pythagorean-theorem` |
| 7 | The law of quadratic reciprocity (Legendre symbols of different odd primes; Gauss's lemma, Eisenstein's formula and a count of lattice points; no supplementary laws) | `theorems/007-quadratic-reciprocity` |
| 8 | The impossibility of trisecting the angle and doubling the cube (coordinate plane; straightedge and the modern compass, which constructs the same points as Euclid's; from O = (0,0) and U = (1,0) no construction gives two points at distance ∛2, and (∛2, 0) is not constructible; with V = (cos α, sin α), 3α = π, the angle UOV = α of 60° cannot be trisected: no three points of a construction from O, U, V form the angle α/3, and no constructible X ≠ O has ∠UOX = α/3; Wantzel's argument with quadratic extensions of subfields of R and two cubics without rational roots) | `theorems/008-trisecting-the-angle-and-doubling-the-cube` |
| 9 | The area of a circle (the open and the closed disc of radius r are measurable and have the plane Lebesgue measure π r²; first 2 ∫ sqrt(r² − t²) dt from −r to r equals π r², with the chain rule, no arcsine; then Cavalieri's principle for the band between −f and f) | `theorems/009-area-of-a-circle`, `theorems/009a-semicircle-bands`, `theorems/009b-area-of-the-disc` |
| 10 | Euler's generalization of Fermat's little theorem (with Fermat's little theorem) | `theorems/010-eulers-theorem` |
| 11 | The infinitude of primes | `theorems/011-infinitude-of-primes` |
| 12 | The independence of the parallel postulate (Tarski's axioms in J. Harrison's form, with second-order continuity; Euclid's axiom 10 is neither implied nor refuted by the axioms 1–9 and 11: the Klein disc is an absolute plane in which it fails, the coordinate plane one in which it holds) | `theorems/012-independence-of-the-parallel-postulate` |
| 13 | The polyhedron formula (V + F = E + 2 for the convex hull of a finite set S of points of R³ that do not lie in a plane; faces in Ziegler's sense, cut out by valid inequalities; V, E, F the numbers of zero-, one- and two-dimensional faces; proof by a sweep with a generic height and counts of incidences) | `theorems/013-polyhedron-formula` |
| 14 | The Basel problem (pi^2/6 is the infinite sum of the numbers 1/(k+1)^2; Matsuoka's proof with the integrals of cos^m t and t^2 cos^m t over [0, pi/2]; zeta is not introduced) | `theorems/014-basel-problem` |
| 15 | The fundamental theorem of integral calculus (integral of a continuous map defined through antiderivatives, whose existence is proved; no Riemann sums) | `theorems/015-fundamental-theorem-of-calculus` |
| 17 | De Moivre's theorem (complex numbers as pairs; natural exponents) | `theorems/017-de-moivre` |
| 18 | Liouville's theorem and transcendental numbers (approximation theorem; Liouville numbers are transcendental; Liouville's constant, the sum of 10^(-(j+1)!), is a Liouville number and hence transcendental) | `theorems/018-liouvilles-theorem` |
| 19 | The four squares theorem (Lagrange; natural numbers; descent with Euler's identity) | `theorems/019-four-squares` |
| 20 | All primes (1 mod 4) equal the sum of two squares (Thue's proof via Wilson's theorem and the pigeonhole principle) | `theorems/020-sum-of-two-squares` |
| 22 | The non-denumerability of the continuum | `theorems/022-non-denumerability-of-the-continuum` |
| 23 | The formula for Pythagorean triples | `theorems/023-pythagorean-triples` |
| 25 | The Schröder–Bernstein theorem | `theorems/025-schroeder-bernstein` |
| 26 | Leibniz's series for π (π/4 is the infinite sum of (−1)^k/(2k+1); through the integrals of the powers of the tangent on [0, π/4], no arc tangent) | `theorems/026-leibniz-series` |
| 27 | Sum of the angles of a triangle (coordinates; angles as real numbers in [0, pi]) | `theorems/027-sum-of-angles-of-a-triangle` |
| 28 | Pascal's hexagon theorem (coordinate plane; arbitrary conics a x² + 2b xy + c y² + 2d x + 2e y + f = 0 that are not the whole plane, including pairs of lines, i.e. Pappus's theorem; opposite sides are different lines; also stated for circles) | `theorems/028-pascals-hexagon-theorem` |
| 29 | Feuerbach's theorem (coordinate plane; every circle through the midpoints of the sides touches every circle that touches the three side lines, i.e. the incircle and the excircles, unless the two circles are equal; also with lengths: the distance of the centres is the sum or the difference of the radii) | `theorems/029-feuerbachs-theorem` |
| 30 | The ballot problem (counts as the sets of the times of the votes for A; uniform probability on these sets) | `theorems/030-ballot-problem` |
| 31 | Ramsey's theorem (finite form for graphs, i.e. two colours and pairs, with the bound C(m+n-2, m-1) of Erdős and Szekeres; no infinite form, no hypergraphs) | `theorems/031-ramseys-theorem` |
| 34 | Divergence of the harmonic series | `theorems/034-divergence-of-the-harmonic-series` |
| 35 | Taylor's theorem (Lagrange remainder; higher derivatives given as a sequence of maps) | `theorems/035-taylors-theorem` |
| 37 | The solution of a cubic (algebraic core of Cardano's method, no roots) | `theorems/037-solution-of-a-cubic` |
| 38 | Arithmetic mean / geometric mean (form with n-th powers and usual form with the n-th root) | `theorems/038-arithmetic-geometric-mean` |
| 39 | Solutions to Pell's equation (existence of a solution with y ≠ 0 for every nonsquare natural number d; Dirichlet's proof by approximation and the pigeonhole principle; no continued fractions, no description of all solutions) | `theorems/039-pells-equation` |
| 40 | Minkowski's fundamental theorem (for the lattice Z^n and the n-dimensional Lebesgue measure, every n: a measurable, convex, symmetric set of measure greater than 2^n contains a point of Z^n other than the origin; via Blichfeldt's theorem) | `theorems/040-minkowskis-fundamental-theorem` |
| 42 | Sum of the reciprocals of the triangular numbers | `theorems/042-reciprocals-of-triangular-numbers` |
| 44 | The binomial theorem | `theorems/044-binomial-theorem` |
| 45 | The partition theorem (partitions as multiplicity sequences; the classes of partitions into odd and into distinct parts are equinumerous; Glaisher's bijection in n steps) | `theorems/045-partition-theorem` |
| 46 | The solution of the general quartic (algebraic core of Ferrari's method, no roots) | `theorems/046-solution-of-a-quartic` |
| 49 | The Cayley-Hamilton theorem (real matrices of every size n; determinants by Laplace expansion; the characteristic polynomial as the polynomial function t -> det(tI - A), whose coefficients exist and are unique; proof by the adjugate and comparison of coefficients) | `theorems/049-cayley-hamilton` |
| 50 | The number of Platonic solids (a convex polytope in R³, not lying in a plane, in which every two-dimensional face contains m edges and every vertex lies on n edges has (m, n) = (3,3), (4,3), (3,4), (5,3) or (3,5); the existence of the five solids is not formalized) | `theorems/050-platonic-solids` |
| 51 | Wilson's theorem (with converse) | `theorems/051-wilsons-theorem` |
| 52 | The number of subsets of a set | `theorems/052-number-of-subsets` |
| 53 | pi is transcendental (Lindemann; Hermite's argument for the product of the factors 1 + e^theta, carried out with formal power series; uses the fundamental theorem of algebra #2) | `theorems/053-pi-is-transcendental` |
| 54 | The Königsberg bridges problem (with Euler's parity condition for loopless multigraphs) | `theorems/054-koenigsberg-bridges` |
| 55 | Product of segments of chords (with the power of a point; circle given by centre and squared radius) | `theorems/055-product-of-segments-of-chords` |
| 56 | The Hermite-Lindemann transcendence theorem (e^alpha is transcendental for every algebraic complex number alpha != 0; complex numbers as pairs, e^(x,y) = (exp(x) cos y, exp(x) sin y), algebraic = root of a nonzero integer polynomial; Hermite's argument for prod B(e^(theta x)) with formal power series, as in #53; uses #2) | `theorems/056-hermite-lindemann` |
| 57 | Heron's formula (coordinates; area defined by the determinant; squared form and usual form with the square root) | `theorems/057-herons-formula` |
| 58 | Formula for the number of combinations | `theorems/058-number-of-combinations` |
| 59 | The laws of large numbers (the weak law in Chebyshev's form: P a probability, Z(0), Z(1), ... real random variables with mean m and variances <= v, pairwise independent; then P(|S_n/n - m| >= e) <= v/(n e^2), so these probabilities tend to 0) | `theorems/059-laws-of-large-numbers` |
| 60 | Bezout's theorem | `theorems/060-bezout` |
| 61 | Theorem of Ceva (signed ratios; with the converse: if the product condition holds, the three cevians meet in a point or the third is parallel to the other two; in a proper triangle they meet if D lies inside BC and E = qC + vA with q > 0) | `theorems/061-theorem-of-ceva` |
| 62 | The fair games theorem (optional stopping: an integrable process is a submartingale iff E f_tau <= E f_pi for bounded stopping times tau <= pi; martingales: E f_tau = E f_0) | `theorems/062-fair-games-theorem` |
| 63 | Cantor's theorem | `theorems/063-cantors-theorem` |
| 64 | L'Hôpital's rule (all cases: limits from the right, from the left, two-sided, at +∞ and at −∞; forms 0/0 and ∞/∞; limits L, +∞, −∞) | `theorems/064-lhopitals-rule` |
| 65 | The isosceles triangle theorem (equal sides give equal base angles; with the converse, Euclid I.6: equal base angles give equal sides for every proper triangle) | `theorems/065-isosceles-triangle` |
| 66 | Sum of a geometric series (finite and infinite) | `theorems/066-geometric-series` |
| 67 | e is transcendental (exp(1) is transcendental in the sense of #18: no polynomial with integer coefficients that is not the zero function has the zero exp(1); Hermite's proof with finite sums in place of integrals) | `theorems/067-e-is-transcendental` |
| 68 | Sum of an arithmetic series | `theorems/068-arithmetic-series` |
| 69 | The greatest common divisor algorithm | `theorems/069-gcd-algorithm` |
| 70 | The perfect number theorem (Euclid and Euler) | `theorems/070-perfect-number-theorem` |
| 71 | The order of a subgroup (Lagrange's theorem) | `theorems/071-order-of-a-subgroup` |
| 72 | Sylow's theorem (all three parts for a finite group with p^k s elements, p prime not dividing s: a subgroup with p^k elements exists; every subgroup of p-power order lies in a conjugate of it, and two such subgroups are conjugate; the number of the subgroups with p^k elements divides s and is of the form p c + 1) | `theorems/072-sylow` |
| 73 | Ascending or descending sequences (Erdős–Szekeres) | `theorems/073-ascending-or-descending-sequences` |
| 74 | The principle of mathematical induction | `theorems/074-mathematical-induction` |
| 75 | The mean value theorem (with Rolle's theorem) | `theorems/075-mean-value-theorem` |
| 76 | Fourier series (pointwise convergence: for a continuous f on [c − π, c + π], an interior point x and a derivative D of f at x, f(x) is the infinite sum of a_0/2, a_1 cos x + b_1 sin x, a_2 cos 2x + b_2 sin 2x, ..., with the Fourier coefficients a_k, b_k of f over this interval; Chernoff's proof with Bessel's inequality for the orthogonal maps sin((n + 1/2)(u − x)); Lean has the convergence in L^2 instead) | `theorems/076-fourier-series` |
| 77 | Sum of k-th powers (Pascal's identity and recursion; no Bernoulli numbers) | `theorems/077-sum-of-kth-powers` |
| 78 | The Cauchy–Schwarz inequality (finite sums; squared form and usual form with square roots) | `theorems/078-cauchy-schwarz` |
| 79 | The intermediate value theorem | `theorems/079-intermediate-value-theorem` |
| 80 | The fundamental theorem of arithmetic | `theorems/080-fundamental-theorem-of-arithmetic` |
| 81 | Divergence of the prime reciprocal series (Erdős's proof; unbounded partial sums and no infinite sum) | `theorems/081-divergence-of-the-prime-reciprocal-series` |
| 82 | Dissection of cubes (half-open cubes with edges parallel to the axes, given by real sequences a, b, c, w for the corners and edges of the cubes k < n; a cube with corner (p, q, r) and edge s is not the disjoint union of n > 1 such cubes with pairwise different edges; the proof of Brooks, Smith, Stone and Tutte that Littlewood called elegant: the smallest cube on the floor of a "valley" is walled in and its top face is a smaller valley; as a minimal counterexample instead of an infinite descent) | `theorems/082-dissection-of-cubes` |
| 83 | The friendship theorem (finite class of people, symmetric irreflexive relation, any two different people have exactly one common friend; proof by counting closed walks modulo a prime) | `theorems/083-friendship-theorem` |
| 84 | Morley's trisector theorem (coordinate plane, angles of #94; for every triangle ABC and points P, Q, R given as intersections of the adjacent trisectors by their angles and their sides of the triangle, |PQ|² = |QR|² = |RP|², also with lengths; the trigonometric proof; the existence of the intersection points is not formalized) | `theorems/084-morleys-theorem` |
| 85 | The divisibility by 3 rule | `theorems/085-divisibility-by-3-rule` |
| 86 | Lebesgue measure and integration (the Lebesgue measure on R by Carathéodory's theorem: a countably additive measure on a sigma-algebra with measure b − a on [a, b]; the integral of measurable maps with values in [0, oo] for an arbitrary measure; monotonicity and the monotone convergence theorem; Fatou's lemma; the integral of integrable real-valued maps, its linearity and the dominated convergence theorem; second file: translation invariance and scaling of the Lebesgue measure, open and closed sets are measurable, the Lebesgue integral of a continuous map over [a, b] equals the integral of #15) | `theorems/086-lebesgue-measure-and-integration`, `theorems/086b-lebesgue-invariance-and-continuous-maps` |
| 87 | Desargues's theorem (coordinate plane; no vertex of the second triangle at the centre or at the corresponding vertex) | `theorems/087-desargues-theorem` |
| 88 | Derangements formula (derangements as injective self-maps without fixed points) | `theorems/088-derangements-formula` |
| 89 | The factor and remainder theorems | `theorems/089-factor-and-remainder-theorems` |
| 90 | Stirling's formula (n! ~ sqrt(2πn) (n/e)^n: for every real sequence s with s(n) sqrt(2πn) (n/e)^n = n! for n ≥ 1, 1 is a limit of s; with the error bound −1/n ≤ s(n) − 1 ≤ 1/n; elementary proof with Wallis integrals and estimates of exp, no logarithms) | `theorems/090-stirlings-formula` |
| 91 | The triangle inequality (real numbers) | `theorems/091-triangle-inequality` |
| 93 | The birthday problem (23 people, 365 days; the numerical inequality is assumed as an axiom after a computation with Python) | `theorems/093-birthday-problem` |
| 94 | The law of cosines (coordinates; in the inner product form and in the usual form with lengths and a real angle) | `theorems/094-law-of-cosines` |
| 95 | Ptolemy's theorem (order of the four points given by polar angles; chord length 2R sin of half the angle) | `theorems/095-ptolemys-theorem` |
| 96 | Principle of inclusion/exclusion (for n finite sets: \|A_1 ∪ ... ∪ A_n\| is the sum of (−1)^(\|J\|+1) \|∩_(j∈J) A_j\| over the nonempty J ⊆ {1, ..., n}, a sum over a finite set; also the cases of two and three sets) | `theorems/096-inclusion-exclusion` |
| 97 | Cramer's rule (real matrices of every size n: every solution of A x = b satisfies det(A) x_i = det(A_i); if det(A) is not 0 there is a solution, it is unique, and the quotients det(A_i)/det(A) are a solution) | `theorems/097-cramers-rule` |
| 98 | Bertrand's postulate (a prime p with n < p <= 2n for every n >= 1; Erdős's proof; the primality of eleven numbers up to 1259 and two groups of numerical inequalities are assumed as axioms after a computation with Python) | `theorems/098-bertrands-postulate` |
| 99 | Buffon's needle problem (the uniform probability on [0,π] × [0,d/2]; the crossing event is measurable with probability 2l/(πd) for l ≤ d, and 2l/(πd) − (2/(πd))(sqrt(l² − d²) + d arcsin(d/l)) + 1 for l ≥ d) | `theorems/099-buffon-needle-problem`, `theorems/099a-buffon-crossing-band`, `theorems/099b-buffon-needle-probability`, `theorems/099c-buffon-long-needle-integral`, `theorems/099d-buffon-long-needle-probability` |
| 100 | Descartes' rule of signs with the parity statement (the number v of sign changes and the number k of positive roots counted with multiplicity satisfy v = k + 2m; k is the length of a factorization (x − r_1)...(x − r_k) q with r_i > 0 and q without positive roots, which exists for every nonzero polynomial) | `theorems/100-descartes-rule-of-signs` |


Theorem files are numbered as in Wiedijk's list. A theorem file may read
another theorem file in the same way as a library file.

## How it was checked

| | |
|---|---|
| Naproche | git tag `naproche-20260903` of `naproche/naproche` (the Isabelle 2026 component; its `math/examples` are identical to the files in `~/A/Wiedijk/naproche`), built in the session with GHC 9.4.7 |
| Prover | Vampire 4.8 HO, "Sledgehammer schedules (2023-10-19)", built from git tag `v4.8HO4Sledgahammer` of `vprover/vampire`. This is the version string of the Vampire binary in `~/A/Wiedijk/atp`; that binary is for macOS and could not be run in the Linux session |
| Options | Naproche defaults (as in Isabelle/jEdit). The files themselves contain `[prover vampire]` and `[timelimit 10]`; `set-sums`, `inside-intervals`, #8, #53, #64, #96, #100 and six files of #56 (`lexical-tops`, `pair-weights`, `root-lists`, `complex-exponential`, `exp-unity`, `lindemann-core`) switch to E (`[prover eprover]`, the E shipped with Naproche; here E 3.1.0 built from source) for some steps and sections; the files of #13 (`library/polytopes`, `pair-counting`) use `[timelimit 15]` to `[timelimit 25]` (every prover task there contains about 150 definitions) |

Result of `check.sh` (every file in its own run; a file brought in by
`[read ...]` is parsed and trusted, not proved again):

A whole run (73948 goals) takes several hours on two cores (the 37 files of #53 alone about 85 minutes).

**Incremental checking.** `check.sh` stores, after a successful run of a
file, a checksum of that file, of all files it reads directly or
indirectly, and of the toolchain (`logs/<name>.sum`). A file whose
checksum is unchanged is skipped; a change in a library file therefore
re-checks that file and everything that depends on it, and nothing else.
`bash check.sh --all` checks everything again.

### Running it in Isabelle 2026

`[read ...]` paths are relative to `$NAPROCHE_HOME/math`. Copy (or link) the
folder `wiedijk` into the `math` folder of the Naproche component of
Isabelle 2026, next to `examples`, and open
`math/wiedijk/theorems/011-infinitude-of-primes.ftl.tex` in Isabelle/jEdit.

## Foundations

**Sets and functions.** Naproche's built-in classes, sets (classes that are
objects), maps and functions (maps that are objects), with the axioms
empty set, separation, pairing, union, power set (`sets`), and: functions
are the maps with a set domain, replacement, extensionality of maps
(`functions`).

**Numbers.** The real numbers are postulated as an ordered field
(`real-numbers`: 10 field axioms, 5 order axioms, "R is a set"). The
completeness axiom is stated in `analysis/completeness`; files that do not
read it use only the ordered field axioms.
The natural numbers are *defined* as the smallest inductive subset of R
(`natural-numbers`). Induction, closure under + and *, discreteness
(m < n implies m + 1 <= n) and the least element principle are theorems.
There is no axiom about natural numbers except

    InductionOrder:  if m < n then m ≺ n

which embeds the order of N into Naproche's built-in induction relation, so
that "proof by induction on n" can be used. It is justified by the least
element principle, which is proved before it, but Naproche cannot check
that justification.

The reason for the top-down arrangement N ⊆ Z ⊆ Q ⊆ R is that there is one
+, one * and one < for all of the library; number theory can be used in
analysis without embeddings.


## Text and proof style

Each file is a LaTeX document: explanatory prose (source or proof plan)
outside the grey boxes, checked ForTheL inside. The theorem file has four
parts: statement and sources, proof plan, what is imported from the
library, formal text.

Proof structure:

* Every definition, axiom, lemma and theorem has a name; proof steps cite
  names: `(by LessAdd)`.
* Claims inside a proof are numbered `(1)`, `(2)`, ... and cited by number:
  `(by 1, PrimeDivisor)`.
* Proofs are typeset as in a textbook: continuous text in paragraphs,
  no indentation. An empty line in the source starts a new paragraph, and
  a new paragraph is started where a new argument begins.
* A statement that has its own subproof (a numbered claim, or
  `Let us show that ...`) starts a new paragraph, and so does its proof
  `Proof. ... Qed.` Cases start a new paragraph as well. The closing
  `End.` / `Qed.` stay at the end of the paragraph they close.
* In the source there is one sentence per line.
* No block of equalities or of argument runs for more than 8 to 10 lines
  without a break: longer proofs are divided into paragraphs (an empty
  line in the source) where a new step of the argument begins. This rule
  was introduced with #65 and the update of #94; the files changed since
  then follow it (#57, #65, #94, `angles`), the older files have not been
  reformatted yet.


## Sources

* Euclid, *Elements*, Book IX, Proposition 20 (Heath's translation).
* G. H. Hardy, E. M. Wright, *An Introduction to the Theory of Numbers*,
  §1.1–1.2, §2.1.
* W. Rudin, *Principles of Mathematical Analysis*, Chapter 1 (ordered
  fields).
* Hardy and Wright, §4.3, Theorem 43; Aristotle, *Prior Analytics* I.23
  (for #1).
* Euclid, *Elements* IX.35 (for #66); the Gauss anecdote (for #68).
* Euclid, *Elements* VII.1-2; D. E. Knuth, *The Art of Computer
  Programming*, Vol. 1, §1.1, Algorithm E (for #69); Bachet de Méziriac
  1624 (for #60).
* Hardy and Wright, §1.3, Theorem 2; Gauss, *Disquisitiones
  Arithmeticae*, art. 16; Euclid, *Elements* VII.30 (for #80).
* al-Karaji, Yang Hui, Pascal 1654 (for #44).
* G. Cantor, letter to Dedekind 1873 and *Über eine Eigenschaft des
  Inbegriffes aller reellen algebraischen Zahlen* (1874) (for #3, #22);
  Euclid, *Elements* II.5, VI.13, and Cauchy, *Cours d'analyse* (1821)
  (for #38).
* Euclid, *Elements* I.47, I.48 (for #4); X, Lemma 1 before Prop. 29, and
  Hardy and Wright, Theorem 225 (for #23).
* É. Bézout 1779, Descartes 1637, Ruffini, Horner (for #89); de Moivre
  1718, da Silva 1854, Sylvester 1883; the proof with the sieve follows
  the usual counting argument, arranged as an induction on n for this
  formalization (for #96).
* B. Pascal, *Essay pour les coniques* (1640); W. Braikenridge and
  C. Maclaurin (the converse, 1733-35); for the proof with coordinates
  in a triangle and the determinant of the three points on a conic
  cf. J. Richter-Gebert, *Perspectives on Projective Geometry*
  (bracket algebra); the arrangement of the elimination
  without division was made for this formalization (for #28 and its
  three library files).
* C. Hermite, *Sur la fonction exponentielle*, C. R. Acad. Sci. Paris
  77 (1873); the simplified proofs of D. Hilbert, A. Hurwitz and
  P. Gordan in Math. Ann. 43 (1893); a textbook version is in
  A. Baker, *Transcendental Number Theory*, Ch. 1. The arrangement
  with Laplace values as finite sums, with the zeros -1, ..., -n and
  with the reversed relation was made for this formalization (for #67
  and its seven library files; references from memory).
* F. Lindemann, *Über die Zahl pi*, Math. Ann. 20 (1882), 213-225;
  D. Hilbert, *Über die Transcendenz der Zahlen e und pi*, Math. Ann.
  43 (1893), 216-219; I. Niven, *Irrational Numbers*, Carus Math.
  Monographs 11 (1956), chapter 9 (for #53; the proof with the
  product of the factors 1 + e^theta; references from memory; the
  arrangement with formal power series, Newton's identities as
  Lambda * Gamma + Lambda' = 0 and the sigmoid series was made for
  this formalization).
* L. Euler, *De summis serierum reciprocarum*, Comm. Acad. Sci.
  Petrop. 7 (1740); Y. Matsuoka, *An elementary proof of the formula
  sum 1/k^2 = pi^2/6*, Amer. Math. Monthly 68 (1961), 485-487 (for
  #14 and its three library files; references from memory).
* L. Sylow, *Théorèmes sur les groupes de substitutions*, Math. Ann. 5
  (1872); H. Wielandt, *Ein Beweis für die Existenz der Sylowgruppen*,
  Arch. Math. 10 (1959); the proofs of the second and third theorem
  by actions on cosets and on the Sylow subgroups are the usual ones,
  e.g. S. Lang, *Algebra*, Ch. I §6 (for #72 and its library files).
* J.-L. Lagrange, *Réflexions sur la résolution algébrique des
  équations* (1771); C. Jordan, *Traité des substitutions* (1870)
  (for #71).
* Euclid, *Elements* IX.36; L. Euler (posthumous, 1849) (for #70);
  P. Erdős, G. Szekeres 1935; A. Seidenberg 1959 (for #73); B. Pascal
  1654; J. Faulhaber 1631; Jacob Bernoulli 1713 (for #77).
* P. de Fermat, letter to Frénicle 1640; L. Euler 1736, 1763; Hardy and
  Wright, §6.3, Theorem 72 (for #10).
* P. de Fermat, letter to Mersenne 1640; L. Euler 1749-1755; A. Thue
  1902; Aigner and Ziegler, *Proofs from THE BOOK* (for #20).
* L. Euler, *Solutio problematis ad geometriam situs pertinentis* (1736);
  C. Hierholzer 1873 (for #54).
* G. Cramer 1750; C. Maclaurin 1748 (for #97).
* A. de Moivre 1707, 1730; L. Euler, *Introductio in analysin
  infinitorum* (1748); W. R. Hamilton 1837 for complex numbers as pairs
  of real numbers (for `complex-numbers` and #17).
* W. Rudin, *Principles of Mathematical Analysis*, Chapter 8 (the
  exponential and trigonometric functions by power series); O. Forster,
  *Analysis 1*, §8 and §14 (for the files on series and elementary
  functions). The proof of the derivative by a term-by-term estimate and
  of the identities by "F' = G, G' = -F" is the standard one, arranged
  to avoid Cauchy products and termwise differentiation theorems.
* E. Waring, *Meditationes Algebraicae* (1770); J.-L. Lagrange 1771;
  Gauss, *Disquisitiones Arithmeticae*, art. 77-78; Hardy and Wright,
  §6.5, Theorem 80 (for #51).
* G. de l'Hôpital, *Analyse des infiniment petits* (1696), Johann
  Bernoulli; W. Rudin, *Principles of Mathematical Analysis*, Theorems
  5.9, 5.13, 5.15; B. Taylor, *Methodus incrementorum* (1715); Lagrange
  1797; A.-L. Cauchy 1829 (for #64, #35).
* M. Rolle 1691; J.-L. Lagrange, *Théorie des fonctions analytiques*
  (1797); A.-L. Cauchy 1823; O. Bonnet in J.-A. Serret, *Cours de calcul
  différentiel et intégral* (1868); P. de Fermat (interior extrema)
  (for #75).
* Heron of Alexandria, *Metrica* I.8; al-Biruni's attribution to
  Archimedes (for #57).
* Euclid, *Elements* II.12, II.13; al-Kashi; F. Viète 1593 (for #94).
* L. Ferrari in Cardano's *Ars magna* (1545), ch. 39; Descartes, *La
  Géométrie* (1637) (for #46).
* G. Cardano, *Ars magna* (1545), del Ferro, Tartaglia (for #37);
  Bhaskara II, Levi ben Gerson, Pascal 1654 (for #58).
* B. Bolzano, *Rein analytischer Beweis ...* (1817); Rudin, Chapter 4
  (for #79).
* W. Rudin, *Principles of Mathematical Analysis*, Chapters 1 and 3
  (suprema, Archimedean property, limits); J. Bernoulli 1689 (Bernoulli's
  inequality).
* Euclid, *Elements* I.32 (for #27), III.35 and III.36 (for #55);
  M. Stewart 1746; G. Ceva 1678; Coxeter and Greitzer, *Geometry
  Revisited* (for #61).
* J. Liouville 1844/1851; Hardy and Wright §11.7 (for #18). P. R. de
  Montmort 1708/1713; L. Euler 1779; Stanley, *Enumerative
  Combinatorics* 1, 2.2 (for #88).
* O. Perron 1914; S. Lang, *Undergraduate Analysis*, Chapter V; Rudin,
  Chapter 6 (for the integral and #15).
* Archimedes, *Measurement of a Circle*, Proposition 1; M. Spivak,
  *Calculus* (for #9; the chain rule after Rudin, Theorem 5.5).
* Ptolemy, *Almagest* I.10; Coxeter and Greitzer, *Geometry Revisited*,
  §2.6 (for #95; the proof here is the trigonometric one).
* G.-L. Leclerc de Buffon 1777; Aigner and Ziegler, *Proofs from THE
  BOOK*, chapter on Buffon's needle problem (for #99).
* G. W. Leibniz 1682 (Mādhava, J. Gregory earlier); Rudin, Theorem 5.3
  (product rule); Spivak, *Calculus* (for `product-rule` and #26).
* L. Euler, *Introductio* I (1748), Ch. 16; J. W. L. Glaisher 1883;
  G. E. Andrews, *The Theory of Partitions*, Ch. 1 (for #45).
* R. Descartes, *La Géométrie* (1637); J. A. Segner 1756, C. F. Gauss
  1828; P. Henrici, *Applied and Computational Complex Analysis* 1,
  §6.2 (for #100).
* C. F. Gauss, *Disquisitiones Arithmeticae* (1801), art. 131 ff.,
  and his third proof (1808); G. Eisenstein 1844; L. Euler 1748
  (criterion); Hardy and Wright §6.5–6.13; Ireland and Rosen, *A
  Classical Introduction to Modern Number Theory*, Ch. 5 (for #7 and
  the three library files).
* J. d'Alembert 1746; C. F. Gauss, dissertation 1799; J.-R. Argand
  1806 and 1814 (the proof by the minimum of the modulus); the proof
  follows the usual textbook form, e.g. H.-D. Ebbinghaus et al.,
  *Numbers*, Ch. 4 (R. Remmert), and K. Königsberger, *Analysis 1*
  (for #2 and the four library files).
* P. Erdős, A. Rényi, V. T. Sós, *On a problem of graph theory*
  (1966); C. Huneke, *The friendship theorem*, Amer. Math. Monthly 109
  (2002); Aigner and Ziegler, *Proofs from THE BOOK*, chapter "Of
  friends and politicians" (for #83; the proof here counts closed
  walks modulo a prime instead of using eigenvalues).
* A. Cayley, *A memoir on the theory of matrices* (1858);
  G. Frobenius 1878; the proof by the adjugate follows the usual
  textbook form, e.g. S. Lang, *Algebra*, Ch. XIV, and M. Artin,
  *Algebra*; the proof of the identity theorem for polynomials by
  2^n P(t) - P(2t) and the proof of the alternating property by a
  double expansion were arranged for this formalization (for #49 and
  the seven library files).
* F. P. Ramsey, *On a problem of formal logic* (1930); P. Erdős,
  G. Szekeres 1935 (for #31).
* J. Bertrand 1845; P. L. Chebyshev 1852; P. Erdős, *Beweis eines
  Satzes von Tschebyschef* (1932); Aigner and Ziegler, *Proofs from
  THE BOOK*, Chapter 2 (for #98 and the two library files
  `prime-powers`, `primorial`; the treatment of prime powers without
  Legendre's formula is arranged for this library).
* J. L. Lagrange 1768; P. G. L. Dirichlet, *Vorlesungen über
  Zahlentheorie* (approximation theorem, 1842); Brahmagupta 628;
  Hardy and Wright §11.3; I. Niven, H. S. Zuckerman, H. L. Montgomery,
  *An Introduction to the Theory of Numbers*, §7.8 (for #39).
* J. L. Lagrange 1770; L. Euler 1748/1773; Hardy and Wright §20.5
  (for #19 and the four-square identity).
* J. Bertrand 1887; Feller I, III.1 (for #30). L. Euler 1737;
  P. Erdős 1938; Aigner and Ziegler, *Proofs from THE BOOK*, Chapter 1
  (for #81). G. Desargues / A. Bosse 1648; Coxeter, *Introduction to
  Geometry*, §14.3 (for #87).
* R. von Mises 1939; W. Feller, *An Introduction to Probability Theory
  and Its Applications* I, II.3 (for #93).
* F. Morley (1899); H. S. M. Coxeter,
  *Introduction to Geometry*, §1.9; H. S. M. Coxeter, S. L. Greitzer,
  *Geometry Revisited*, §2.9 (for #84; references from memory; the
  proof here is the trigonometric one with
  4 sin x sin(60° + x) sin(60° − x) = sin 3x).
* J. Stirling, *Methodus differentialis* (1730); A. de Moivre,
  *Miscellanea analytica* (1730); J. Wallis, *Arithmetica infinitorum*
  (1656); H. Robbins, *A remark on Stirling's formula*, Amer. Math.
  Monthly 62 (1955) (for #90 and its two library files; references from
  memory; the proof through d(n) = (n!)² e^(2n)/n^(2n+1), the step
  inequalities for e^y and the Wallis integrals was arranged for this
  formalization).
* K. W. Feuerbach, *Eigenschaften einiger merkwürdigen Punkte des
  geradlinigen Dreiecks* (1822); H. S. M. Coxeter, S. L. Greitzer,
  *Geometry Revisited*, §5.6 (for #29; references from memory; the
  computation in a frame on the side BC and the criterion
  (d - s - r)² = 4 s r for touching circles were arranged for this
  formalization).
* Euclid, *Elements* I.5 and I.6, and Proclus' commentary for Pappus'
  proof (for #65).
* Euclid, *Elements* I.20 (for #91); A.-L. Cauchy, *Cours d'analyse*
  (1821), Bunyakovsky 1859, Schwarz 1888 (for #78).
* G. Cantor, *Über eine elementare Frage der Mannigfaltigkeitslehre*
  (1891) (for #63).
* Dedekind 1887, Schröder 1896, Bernstein 1897 (in Borel's *Leçons sur la
  théorie des fonctions*, 1898); S. Banach, *Un théorème sur les
  transformations biunivoques* (1924); B. Knaster, A. Tarski, *Un théorème
  sur les fonctions d'ensembles* (1928) (for #25 and `fixed-points`).
* Leibniz/Huygens 1672 (for #42); N. Oresme, about 1350 (for #34).
* P. R. Halmos, *Naive Set Theory*, §12 (recursion theorem).
* R. Dedekind, *Was sind und was sollen die Zahlen?* (1888); G. Peano,
  *Arithmetices principia* (1889) (for #74).
* <https://en.wikipedia.org/wiki/Euclid%27s_theorem> (the variation with a
  number divisible by all of 1,...,n).
* The examples of the Naproche distribution (`preliminaries`,
  `euclid_primes`, `100_theorems`) and the Halmos formalization in
  `~/A/Wiedijk/etc` for conventions.
* R. L. Brooks, C. A. B. Smith, A. H. Stone, W. T. Tutte, *The dissection of rectangles into squares*, Duke Mathematical Journal 7 (1940), and J. E. Littlewood, *A Mathematician's Miscellany* (1953) (#82; cited from memory, the proof follows the usual presentation and the Lean archive file).

* J. Fourier, *Théorie analytique de la chaleur* (1822); P. G. Lejeune
  Dirichlet, *J. reine angew. Math.* 4 (1829); P. R. Chernoff, Pointwise
  convergence of Fourier series, *Amer. Math. Monthly* 87 (1980), 399–400;
  F. W. Bessel 1828 for the inequality (for #76).

The quotations and section/theorem numbers from Euclid, Aristotle, Hardy
and Wright, Gauss, Halmos, Knuth, Dedekind and Peano in the `.ftl.tex` files were written from
memory and have not been compared with the books.
