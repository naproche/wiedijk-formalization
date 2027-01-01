# The computation behind #32 (four color theorem)

The axiom *UnavoidableConfigurations* in `library/graph-theory/unavoidable-patches` says that there are a finite set A of reducible patches and a finite set of rules
with certain properties. These programs check it for a concrete choice:

- A: the 633 configurations of Robertson, Sanders, Seymour and Thomas with their contracts, each also as a mirror image (1,266 patches);
- the rules: their 32 discharging rules, the first one twice because it sends two units, each also as a mirror image if this is a different rule (71 patterns).

The two lists are read from the formal proof of G. Gonthier: `theories/proof/configurations.v` and `theories/proof/discharge.v` in
<https://github.com/rocq-community/fourcolor> (commit c1d6b1c, licence CeCILL-B). Only the lists are used, none of the checking programs of that proof.

## What is checked

1. **The patches** (`conditions.py`; literally `formal.py 1`). Every configuration is a patch in the sense of `graph-theory/patches`, and its contract is a contract.
2. **Reducibility** (`reduce.c`). For every patch: a Kempe closed set of colourings of the rim that contains a contracted colouring contains a colouring that extends into the patch.
   The program computes the largest Kempe closed set without an extending colouring and checks that it has no contracted member.
   1,073,940,396 colourings of rims; 249 configurations are reducible without the contract.
3. **At most five rules at a dart** (`flow.cpp`). If more than five rules hold at a dart, then a configuration occurs. 144 sequences of degrees around the vertex that sends.
4. **Overcharged vertices** (`unav.cpp`). If a vertex with d <= 11 darts has a positive charge after the discharging, then a configuration occurs.

   | d | sequences of degrees of the neighbours, up to symmetry | search nodes | failures |
   |---|---|---|---|
   | 5 | 377 | 377 | 0 |
   | 6 | 1,187 | 44,589 | 0 |
   | 7 | 3,046 | 214,314 | 0 |
   | 8 | 5,738 | 265,000 | 0 |
   | 9 | 9,604 | 165,566 | 0 |
   | 10 | 13,809 | 71,751 | 0 |
   | 11 | 15,756 | 28,598 | 0 |

## Why finitely many tables suffice

Let v be a vertex with d darts in a triangulated system in which every vertex has at least five darts. A table contains the numbers of darts of the neighbours of v and of the vertices around them (9 stands for
"9 or more"). Every rule that sends a unit to v or from v looks only at these vertices. If a configuration fits into the table, then it occurs in the system: walk from v along the same edges. It does not matter
whether two places of the table are the same vertex of the system. So the system may lie on any surface. The program accepts a configuration only if all its inner edges lie in the table. This could lead to false alarms, but not to false successes.

## Comparison with the wording of the axiom

The programs of 2-4 use fast representations. `formal.py` and `rulesem.py` are literal transcriptions of the ForTheL definitions (the names of the definitions are given in comments) and compare them with the fast programs:

- `formal.py 1`: all 1,266 patches satisfy every condition in the definitions *Patch* and *Contract*.
- `formal.py 2`: for the configurations 1, 2 and 3 and their mirror images the definition of a reducible patch, applied word for word, gives the same numbers of colourings as `reduce.c`, and the patches are reducible.
  The noncrossing partitions of the definition and those of the program are the same for up to 7 points.
- `rulesem.py 1 12`: 12 random triangulations of the sphere, the torus and the surfaces of genus 2 and 3. In 239,838 tests of a rule at a dart the definition *RuleHolds* and the programs agree. The hypothesis of
  the axiom held in 11 of the 12 triangulations, and a patch of A occurred in each of them, in the sense of the definition.

Controls that must fail do fail (`controls.sh`): a single vertex with 5 or 6 darts is not reducible (with 4 it is); without configuration 1 the search finds 4,184 cases of an overcharged vertex with 5 darts and no
configuration, and with one unit less for the first rule 1,380,102.

## Files

| File | |
|---|---|
| `cf.py`, `patch.py`, `rules.py` | read the two lists; build the patches (K, r, e, X) and the rules |
| `conditions.py` | the conditions on patches and contracts |
| `export_reduce.py`, `reduce.c` | reducibility |
| `export_unav.py`, `flow.cpp`, `unav.cpp` | unavoidability |
| `formal.py`, `rulesem.py` | transcription of the ForTheL definitions, comparison with the programs |
| `run.sh`, `reduce.out`, `unav.out` | the whole check and its results (`run.sh` also writes the input files `all.txt` and `unav.txt`) |
| `controls.py`, `controls.sh`, `controls-reduce.txt`, `controls.out` | the controls |
| `planar.py` | triangulations as permutations of darts, for the tests |

## How to run

    git clone https://github.com/rocq-community/fourcolor     # commit c1d6b1c
    FOURCOLOR=/path/to/fourcolor sh run.sh                     # about 75 minutes on one core
    FOURCOLOR=/path/to/fourcolor python3 formal.py 1
    FOURCOLOR=/path/to/fourcolor python3 rulesem.py 1 12

Needed: Python 3, gcc and g++.
