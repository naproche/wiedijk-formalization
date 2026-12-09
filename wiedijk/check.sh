#!/bin/bash
# Proof-check the whole Wiedijk development, every file in its own Naproche run.
#
# The files select the prover and the time limit themselves
# ([prover vampire], [timelimit 10]); otherwise Naproche runs with its
# default options, as it does inside Isabelle/jEdit.
#
# Requires:
#   NAPROCHE                 path of the Naproche executable
#   NAPROCHE_VAMPIRE         path of vampire
#   NAPROCHE_EPROVER         path of eprover (only used if a file asks for it)
#   NAPROCHE_FORMALIZATIONS  the directory that contains the folder "wiedijk"
#                            (in Isabelle: $NAPROCHE_HOME/math)
# Run from the folder "wiedijk".  Logs are written to logs/.
#
# Incremental checking: after a successful run, a checksum of the file, of
# all files that it reads (directly or indirectly) and of the toolchain is
# stored in logs/<name>.sum.  A file whose checksum is unchanged is skipped.
#   bash check.sh          check only what changed
#   bash check.sh --all    check everything again
#   bash check.sh --seed   do not check; record checksums for all files whose
#                          present log says "verification successful" (only
#                          correct if the logs belong to the present sources)
FILES="
library/basis/vocabulary
library/basis/sets
library/basis/functions
library/basis/real-numbers
library/basis/natural-numbers
library/basis/finite-sets
library/basis/integers
library/basis/rational-numbers
library/basis/recursion
library/basis/sums-and-powers
library/basis/binomial-coefficients
library/set-theory/fixed-points
library/set-theory/equinumerosity
library/combinatorics/cardinality
library/combinatorics/counting-maps
library/combinatorics/pair-counting
library/combinatorics/two-sets
library/combinatorics/set-sums
library/combinatorics/probability
library/combinatorics/square-tilings
library/analysis/absolute-value
library/analysis/powers
library/analysis/completeness
library/analysis/completeness-roots
library/analysis/liouville-constant
library/analysis/convergence
library/analysis/power-estimates
library/analysis/continuity
library/analysis/extreme-values
library/analysis/differentiation
library/analysis/derivative-rules
library/analysis/cauchy-mean-value
library/analysis/approaches
library/analysis/inside-intervals
library/analysis/lhopital-core
library/analysis/polynomial-derivatives
library/analysis/sign-changes
library/analysis/taylor-remainder
library/algebra/groups
library/algebra/polynomials
library/algebra/complex-numbers
library/algebra/four-square-identity
library/geometry/plane
library/analysis/series
library/analysis/exponential-series
library/analysis/elementary-functions
library/analysis/trigonometric-identities
library/analysis/roots
library/analysis/pi
library/analysis/arc-functions
library/analysis/integral
library/analysis/chain-rule
library/analysis/product-rule
library/geometry/angles
library/geometry/lines
library/number-theory/divisibility
library/number-theory/primes
library/number-theory/parity
library/number-theory/gcd
library/number-theory/euclids-lemma
library/number-theory/modular-inverses
library/number-theory/paired-products
library/number-theory/residues
library/number-theory/units
library/number-theory/divisor-sums
library/number-theory/congruences
library/number-theory/rearrangement
library/number-theory/quadratic-residues
library/number-theory/prime-powers
library/number-theory/primorial
library/algebra/complex-modulus
library/algebra/complex-polynomials
library/algebra/polynomial-bounds
library/analysis/minimum-on-a-square
library/basis/class-recursion
library/algebra/double-sums
library/algebra/matrices
library/algebra/determinants
library/algebra/determinant-columns
library/algebra/polynomial-identity
library/algebra/matrix-polynomials
library/algebra/determinant-rows
library/algebra/adjugate
library/algebra/subgroups
library/algebra/translates
library/algebra/group-actions
library/algebra/orbit-counting
library/algebra/translation-action
library/algebra/conjugates
library/algebra/coset-space
library/algebra/sylow-families
library/number-theory/binomial-descent
library/algebra/three-unknowns
library/geometry/triangle-coordinates
library/geometry/conics
library/algebra/plane-identities
library/algebra/feuerbach-identities
library/geometry/frames
library/geometry/circles
library/algebra/morley-identities
library/analysis/morley-trigonometry
library/geometry/sine-rule
library/algebra/subfields
library/geometry/constructions
library/geometry/tarski-axioms
library/geometry/segment-algebra
library/geometry/segments
library/geometry/segment-pasch
library/geometry/segment-construction
library/geometry/segment-rays
library/geometry/segment-dimension
library/geometry/segment-continuity
library/geometry/euclidean-relations
library/geometry/euclidean-axioms
library/geometry/tarski-euclidean-model
library/geometry/klein-algebra
library/geometry/klein-points
library/geometry/klein-weights
library/geometry/klein-construction
library/geometry/klein-betweenness
library/geometry/klein-dimension
library/geometry/klein-relations
library/geometry/klein-axioms
library/number-theory/integer-multiples
library/algebra/polynomial-products
library/algebra/laplace-values
library/analysis/exponential-function
library/algebra/hermite-polynomials
library/number-theory/prime-factorials
library/analysis/laplace-error
library/analysis/wallis-integrals
library/analysis/weighted-cosine-integrals
library/analysis/exponential-bounds
library/analysis/wallis-products
library/analysis/inner-products
library/analysis/bessel-inequality
library/analysis/sine-waves
library/analysis/quotient-continuity
library/analysis/fourier-tools
library/analysis/extended-numbers
library/analysis/sigma-algebras
library/analysis/measures
library/analysis/outer-measures
library/number-theory/pairing
library/analysis/series-rearrangement
library/analysis/generated-outer-measures
library/analysis/half-open-intervals
library/analysis/lebesgue-measure
library/analysis/integration
library/analysis/layer-refinement
library/analysis/integrals-over-sets
library/analysis/series-prefixes
library/analysis/constant-shifts
library/analysis/measurable-sums
library/analysis/staircases
library/analysis/integral-additivity
library/analysis/integral-sigma-additivity
library/analysis/integral-scaling
library/analysis/measurable-limits
library/analysis/measurable-products
library/analysis/extended-products
library/analysis/probability-spaces
library/analysis/independence
library/analysis/variance
library/analysis/signed-maps
library/analysis/signed-integrals
library/analysis/stopping-times
library/analysis/optional-stopping
library/analysis/fatou
library/analysis/signed-arithmetic
library/analysis/integral-linearity
library/analysis/dominated-convergence
library/analysis/lebesgue-invariance
library/analysis/open-intervals
library/analysis/open-sets
library/analysis/trace-measures
library/analysis/set-integral-bounds
library/analysis/interval-measure
library/analysis/map-increments
library/analysis/interval-integrals
library/analysis/continuous-bounds
library/analysis/continuous-integrals
library/analysis/real-products
library/analysis/real-independence
library/analysis/product-expectation
library/analysis/capped-integrals
library/analysis/orthogonal-sums
library/analysis/partial-sum-maps
library/analysis/centred-maps
library/analysis/markov-bound
library/analysis/square-deviations
library/analysis/centred-trains
library/analysis/weak-law
library/analysis/stochastic-independence
library/analysis/map-series
library/analysis/weighted-covers
library/analysis/sections
library/analysis/rectangle-gauge
library/analysis/rectangles
library/analysis/gauge-splitting
library/analysis/rectangle-splitting
library/analysis/product-measure
library/analysis/images
library/analysis/preserved-measures
library/analysis/gauge-preservation
library/analysis/paired-maps
library/analysis/rectangle-preservation
library/analysis/product-preservation
library/analysis/pulled-measures
library/analysis/tuples
library/analysis/tuple-splitting
library/analysis/tuple-translations
library/analysis/tuple-measures
library/analysis/lebesgue-line-maps
library/analysis/tuple-sets
library/analysis/unit-mass
library/analysis/box-measures
library/analysis/box-base
library/analysis/product-slab
library/analysis/box-ladders
library/analysis/lebesgue-n
library/analysis/even-floors
library/analysis/even-tuples
library/analysis/even-enumeration
library/analysis/lattice-pieces
library/analysis/lattice-collisions
library/analysis/blichfeldt
library/analysis/integer-points
library/analysis/box-blichfeldt
library/analysis/box-minkowski
library/analysis/generated-sigma-algebras
library/analysis/dynkin-systems
library/analysis/measure-uniqueness
library/analysis/section-measurability
library/analysis/section-maps
library/analysis/positive-scales
library/analysis/map-sections
library/analysis/section-integrals
library/analysis/tonelli
library/analysis/fubini-tools
library/analysis/fubini
library/analysis/tonelli-fubini
library/analysis/lebesgue-exhaustion
library/analysis/square-products
library/analysis/plane-measure
library/analysis/dyadic-gaps
library/analysis/graph-regions
library/analysis/integral-transfer
library/analysis/region-integrals
library/analysis/region-areas
library/analysis/plane-areas
library/analysis/plane-sections
library/analysis/graph-bands
library/analysis/band-sections
library/analysis/plane-cavalieri
library/analysis/continuous-minima
library/analysis/uniform-distributions
library/analysis/integral-pieces
library/analysis/discs
library/analysis/disc-bands
library/analysis/tangent-inequality
library/algebra/convolution
library/algebra/cauchy-products
library/algebra/series-derivatives
library/algebra/sigmoid-sequences
library/algebra/series-tools
library/algebra/series-bounds
library/algebra/power-towers
library/algebra/descents
library/algebra/hermite-identity
library/algebra/hermite-integrality
library/algebra/hermite-upper-bound
library/algebra/hermite-lower-bound
library/algebra/hermite-bound
library/analysis/factorial-gates
library/analysis/sine-cosine-tails
library/algebra/complex-series
library/algebra/complex-series-ring
library/algebra/complex-series-derivatives
library/algebra/exponential-recursion
library/algebra/formal-exponentials
library/algebra/linear-factors
library/algebra/series-ladders
library/algebra/newton-identities
library/algebra/power-sum-series
library/algebra/series-twists
library/algebra/dampers
library/algebra/subset-sums
library/algebra/series-splitting
library/algebra/root-splitting
library/algebra/rotated-roots
library/algebra/series-integrality
library/algebra/lindemann-stages
library/algebra/series-growth
library/algebra/partial-sum-bounds
library/algebra/lindemann-data
library/algebra/lindemann-roots
library/algebra/weighted-sums
library/algebra/weighted-rests
library/algebra/feed-sequences
library/algebra/twist-stages
library/algebra/twist-sums
library/algebra/lexical-tops
library/algebra/square-sums
library/algebra/pair-weights
library/algebra/root-lists
library/algebra/integer-polynomials
library/analysis/complex-exponential
library/analysis/twist-settling
library/analysis/exp-unity
library/analysis/lindemann-core
theorems/001-irrationality-of-sqrt-2
theorems/002-fundamental-theorem-of-algebra
theorems/003-denumerability-of-the-rationals
theorems/004-pythagorean-theorem
theorems/007-quadratic-reciprocity
theorems/008-trisecting-the-angle-and-doubling-the-cube
theorems/009-area-of-a-circle
theorems/009a-semicircle-bands
theorems/009b-area-of-the-disc
theorems/010-eulers-theorem
theorems/014-basel-problem
theorems/015-fundamental-theorem-of-calculus
theorems/017-de-moivre
theorems/018-liouvilles-theorem
theorems/019-four-squares
theorems/020-sum-of-two-squares
theorems/011-infinitude-of-primes
theorems/012-independence-of-the-parallel-postulate
library/polytopes/space-vectors
library/polytopes/space-products
library/polytopes/convex-hulls
library/polytopes/finite-extrema
library/polytopes/polytope-faces
library/polytopes/polytope-edges
library/polytopes/quadratic-tails
library/polytopes/generic-heights
library/polytopes/two-extremes
library/polytopes/facet-corners
library/polytopes/corner-edges
library/polytopes/edge-lines
library/polytopes/edge-fan
library/polytopes/edge-cuts
library/polytopes/edge-facets
library/polytopes/crossing-pairs
library/polytopes/crossing-fan
library/polytopes/crossing-facets
library/polytopes/crossing-extremes
library/polytopes/crossing-cuts
library/polytopes/crossing-count
library/polytopes/incidence-counts
library/polytopes/polytope-counting
library/polytopes/face-lines
library/polytopes/middle-vertices
library/polytopes/edge-stars
library/polytopes/regular-counts
library/polytopes/platonic-pairs
theorems/013-polyhedron-formula
theorems/022-non-denumerability-of-the-continuum
theorems/023-pythagorean-triples
theorems/025-schroeder-bernstein
theorems/026-leibniz-series
theorems/027-sum-of-angles-of-a-triangle
theorems/028-pascals-hexagon-theorem
theorems/029-feuerbachs-theorem
theorems/031-ramseys-theorem
theorems/034-divergence-of-the-harmonic-series
theorems/035-taylors-theorem
theorems/037-solution-of-a-cubic
theorems/038-arithmetic-geometric-mean
theorems/039-pells-equation
theorems/040-minkowskis-fundamental-theorem
theorems/042-reciprocals-of-triangular-numbers
theorems/044-binomial-theorem
theorems/045-partition-theorem
theorems/046-solution-of-a-quartic
theorems/049-cayley-hamilton
theorems/050-platonic-solids
theorems/051-wilsons-theorem
theorems/052-number-of-subsets
theorems/053-pi-is-transcendental
theorems/054-koenigsberg-bridges
theorems/055-product-of-segments-of-chords
theorems/056-hermite-lindemann
theorems/057-herons-formula
theorems/058-number-of-combinations
theorems/059-laws-of-large-numbers
theorems/060-bezout
theorems/061-theorem-of-ceva
theorems/062-fair-games-theorem
theorems/063-cantors-theorem
theorems/064-lhopitals-rule
theorems/065-isosceles-triangle
theorems/066-geometric-series
theorems/067-e-is-transcendental
theorems/068-arithmetic-series
theorems/069-gcd-algorithm
theorems/070-perfect-number-theorem
theorems/071-order-of-a-subgroup
theorems/072-sylow
theorems/073-ascending-or-descending-sequences
theorems/074-mathematical-induction
theorems/075-mean-value-theorem
theorems/076-fourier-series
theorems/077-sum-of-kth-powers
theorems/078-cauchy-schwarz
theorems/079-intermediate-value-theorem
theorems/080-fundamental-theorem-of-arithmetic
theorems/083-friendship-theorem
theorems/084-morleys-theorem
theorems/085-divisibility-by-3-rule
theorems/086-lebesgue-measure-and-integration
theorems/086b-lebesgue-invariance-and-continuous-maps
theorems/087-desargues-theorem
theorems/088-derangements-formula
theorems/089-factor-and-remainder-theorems
theorems/090-stirlings-formula
theorems/091-triangle-inequality
theorems/093-birthday-problem
theorems/030-ballot-problem
theorems/081-divergence-of-the-prime-reciprocal-series
theorems/082-dissection-of-cubes
theorems/094-law-of-cosines
theorems/095-ptolemys-theorem
theorems/096-inclusion-exclusion
theorems/097-cramers-rule
theorems/098-bertrands-postulate
theorems/099-buffon-needle-problem
theorems/099a-buffon-crossing-band
theorems/099b-buffon-needle-probability
theorems/099c-buffon-long-needle-integral
theorems/099d-buffon-long-needle-probability
theorems/100-descartes-rule-of-signs
"
MODE="$1"
mkdir -p logs

if command -v sha256sum >/dev/null 2>&1; then HASH="sha256sum"; else HASH="shasum -a 256"; fi

# all files that a file reads, directly or indirectly (paths relative to
# $NAPROCHE_FORMALIZATIONS), including the file itself
deps() {
  echo "$1"
  grep -o '\[read \\path{[^}]*}\]' "$NAPROCHE_FORMALIZATIONS/$1" | sed 's/.*{\(.*\)}.*/\1/' |
    while read -r d; do deps "$d"; done
}

TOOLS="$( ( $HASH < "$NAPROCHE"; "$NAPROCHE_VAMPIRE" --version < /dev/null 2>&1 | head -1 ) | $HASH | cut -d' ' -f1 )"

checksum() {
  ( echo "$TOOLS"
    deps "wiedijk/$1.ftl.tex" | sort -u | while read -r d; do
      echo "== $d"; cat "$NAPROCHE_FORMALIZATIONS/$d"
    done ) | $HASH | cut -d' ' -f1
}

skipped=0; checked=0
for f in $FILES; do
  b="$(basename "$f")"
  log="logs/$b.log"
  sum="$(checksum "$f")"
  if [ "$MODE" = "--seed" ]; then
    if [ "$(grep -o 'verification [a-z]*' "$log" 2>/dev/null | tail -1)" = "verification successful" ]; then
      echo "$sum" > "logs/$b.sum"; echo "seeded   $b"
    else
      echo "NOT seeded (no successful log): $b"
    fi
    continue
  fi
  if [ "$MODE" != "--all" ] && [ -f "logs/$b.sum" ] && [ "$(cat "logs/$b.sum")" = "$sum" ] &&
     [ "$(grep -o 'verification [a-z]*' "$log" 2>/dev/null | tail -1)" = "verification successful" ]; then
    printf "%-36s %-24s %s\n" "$b" "unchanged, skipped" \
      "$(grep -E '^\[Main\] sections' "$log" | sed 's/.*goals/goals/; s/ - trivial.*//')"
    skipped=$((skipped+1))
    continue
  fi
  rm -f "logs/$b.sum"
  for try in 1 2 3; do
    ( cd "$NAPROCHE_FORMALIZATIONS" && "$NAPROCHE" --dialect=tex "wiedijk/$f.ftl.tex" ) > "$log" 2>&1
    # A run that stops with "No prover response" (the prover crashed, see
    # README) says nothing about the proof and is repeated.
    grep -q "No prover response" "$log" || break
    echo "   (no prover response in $b, run $try; repeating)"
  done
  result="$(grep -o 'verification [a-z]*' "$log" | tail -1)"
  [ "$result" = "verification successful" ] && echo "$sum" > "logs/$b.sum"
  checked=$((checked+1))
  printf "%-36s %-24s %s\n" "$b" "$result" \
    "$(grep -E '^\[Main\] sections' "$log" | sed 's/.*goals/goals/; s/ - trivial.*//')"
done
[ "$MODE" = "--seed" ] || echo "checked $checked, skipped $skipped unchanged"
