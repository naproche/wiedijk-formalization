WIEDIJK'S "100 THEOREMS" IN NAPROCHE
====================================

A library of mathematics and, on top of it, formalizations of 87 of the
theorems on Freek Wiedijk's list "Formalizing 100 Theorems"
(https://www.cs.ru.nl/~freek/100/), written in ForTheL, the controlled
natural language of the Naproche proof checker, and checked by the
Naproche of Isabelle 2026.


1. WHAT THIS IS
---------------

Naproche checks mathematical texts written in ForTheL, a controlled
fragment of ordinary mathematical English with LaTeX formulas. Every
definition, lemma and proof step of a text is translated into first-order
logic, and each step is verified by an automated theorem prover (Vampire
or E). A file that passes is reported as "verification successful".

Each file of this collection is at the same time a LaTeX document that
reads like a chapter of a textbook: explanatory text, definitions,
theorems and proofs in ordinary mathematical language, with the formal
parts in grey boxes. A typeset PDF lies next to every source file.

The material consists of

  - a library of 339 files that builds the necessary mathematics from
    axioms for classes, sets and the real numbers: natural numbers,
    integers and rationals inside the reals, recursion, finite sums,
    counting, elementary number theory, real analysis (limits, series,
    continuity, derivatives, integrals, exp, sin, cos, pi), complex
    numbers and polynomials, linear algebra, group theory, formal power
    series, plane geometry, Tarski's axioms, convex polytopes, measure
    and integration, probability;

  - 94 theorem files with 87 of the 100 theorems. Formalized are all
    theorems except numbers 5, 6, 16, 21, 24, 32, 33, 36, 41, 43, 47, 48
    and 92 (the prime number theorem, Goedel's incompleteness theorem,
    Abel-Ruffini, Green, the independence of the continuum hypothesis,
    the four colour theorem, Fermat's last theorem, Brouwer, Puiseux, the
    isoperimetric theorem, the central limit theorem, Dirichlet's theorem
    and Pick's theorem).

All 433 files have been checked, about 74,000 proof goals in total. Two
theorems use numerical facts that were computed outside Naproche and are
stated as axioms: #93 (birthday problem) and #98 (Bertrand's postulate).

Further documentation:

  README.md               detailed documentation: how each theorem is
                          stated, the foundations, the checking results,
                          and many observations about Naproche
  lean-comparison.pdf     the formal statements compared with those of
                          the Lean formalizations of the same theorems
  library-catalogue.pdf   the library files ordered by mathematical area,
                          with contents, sizes and the theorems using them


2. CONTENTS OF THE FOLDER
-------------------------

  library/<area>/*.ftl.tex   the library, in the areas basis, set-theory,
                             combinatorics, number-theory, analysis,
                             algebra, geometry, polytopes
  theorems/NNN-*.ftl.tex     the theorem files (NNN = number on
                             Wiedijk's list; some theorems are split
                             into several files, e.g. 099, 099a, ...)
  *.pdf                      next to every source: its typeset version
  latex/                     naproche.sty (from the Naproche
                             distribution) and wiedijk.sty (macros)
  check.sh                   checks all files in dependency order
  naproche_check.py          checks all files of a folder
  README.md, README.TXT      documentation

The files refer to each other by [read ...] instructions with paths of
the form

    [read \path{wiedijk/library/basis/sets.ftl.tex}]

These paths are relative to the folder that CONTAINS this folder, and
they start with "wiedijk". Therefore:

    THE FOLDER MUST BE NAMED "wiedijk".

When you clone the repository, name the target folder accordingly:

    git clone <repository URL> wiedijk


3. REQUIREMENTS
---------------

  - Naproche together with the provers Vampire and E. The simplest way
    to get all three is Isabelle 2026 (https://isabelle.in.tum.de),
    which contains Naproche as a component. The files were checked with
    the Naproche of Isabelle 2026 (git tag naproche-20260903 of
    https://github.com/naproche/naproche), Vampire 4.8 and E 3.1.

  - For the command-line checks: bash (check.sh) or Python 3.8 or later
    (naproche_check.py; only the standard library is used).

  - Memory: most files need up to about 2 GB; some files of the measure
    theory and the polytopes need more, up to about 6 GB. 16 GB of RAM
    are comfortable.

  - To typeset the PDFs yourself: a TeX installation with pdflatex.


4. WORKING WITH ISABELLE 2026 (INTERACTIVE)
-------------------------------------------

Isabelle/jEdit checks Naproche files continuously while you read and
edit them, and shows the results directly in the text.

Step 1: Find the "math" folder of Naproche in your Isabelle installation.
In a terminal, run Isabelle's command-line tool:

    macOS:    /Applications/Isabelle2026.app/bin/isabelle getenv NAPROCHE_FORMALIZATIONS
    Linux:    <Isabelle directory>/bin/isabelle getenv NAPROCHE_FORMALIZATIONS
    Windows:  run the same command in the Cygwin terminal of Isabelle

The answer is the folder "math" of the Naproche component; it already
contains the folder "examples" with the examples of the Naproche
distribution.

Step 2: Copy this folder into that "math" folder, under the name
"wiedijk", next to "examples", or put a symbolic link there, e.g.

    ln -s /path/to/wiedijk <math folder>/wiedijk

(On macOS the math folder lies inside the application bundle
Isabelle2026.app. If you prefer not to change the installation, use the
command-line route of section 5, which works with the folder anywhere.)

Step 3: Start Isabelle 2026 and open a file, for example

    <math folder>/wiedijk/theorems/011-infinitude-of-primes.ftl.tex

Naproche starts checking at once. Files that are brought in by [read]
are parsed and trusted, not proved again; to check a library file, open
that file itself. Small files take seconds, large ones several minutes,
because every file first reads the library it depends on.


5. CHECKING FROM THE COMMAND LINE
---------------------------------

The two scripts run Naproche without the Isabelle user interface. They
check each file in its own Naproche run, exactly as Isabelle/jEdit does,
and write a log per file. A full check of all 433 files takes several
hours (less with parallel runs on a machine with several cores).

5.1 naproche_check.py (recommended)

Run it from the folder that contains "wiedijk":

    python3 wiedijk/naproche_check.py wiedijk/theorems
    python3 wiedijk/naproche_check.py -r wiedijk/library      # with subfolders
    python3 wiedijk/naproche_check.py -r -j 2 wiedijk         # everything, 2 runs at a time
    python3 wiedijk/naproche_check.py --list -r wiedijk       # only show what would be checked

The script finds Naproche, Vampire and E through Isabelle: it calls
"isabelle getenv", using the newest /Applications/Isabelle*.app on macOS
or an "isabelle" command on the PATH (or the variable ISABELLE). With
another installation give the paths explicitly:

    --isabelle PATH      the isabelle command
    --naproche PATH      the Naproche executable
    --vampire PATH       vampire
    --eprover PATH       eprover

(or set the variables NAPROCHE, NAPROCHE_VAMPIRE, NAPROCHE_EPROVER).

The files of a folder are checked after the files of that folder that
they read. Logs are written to <folder>/logs: one .log per file and a
summary.txt with result, number of goals and time for every file; for a
failure the summary shows the first failing step. The checking is
incremental: a file is skipped if neither it, nor any file it reads, nor
the toolchain changed since its last successful check (the checksums are
kept in .sum files in the logs folder). Options:

    --all          check every file again
    -j N           N Naproche runs in parallel (each may need 2 GB or more)
    --timeout S    stop a run after S seconds
    --help         all options

The exit status is 0 if every file was verified.

5.2 check.sh

check.sh checks all 433 files, in the order of their dependencies. It
needs four environment variables. With Isabelle 2026 installed (adapt
the path of isabelle):

    ISA=/Applications/Isabelle2026.app/bin/isabelle
    export NAPROCHE=$($ISA getenv -b NAPROCHE_EXE)
    export NAPROCHE_VAMPIRE=$($ISA getenv -b NAPROCHE_VAMPIRE)
    export NAPROCHE_EPROVER=$($ISA getenv -b NAPROCHE_EPROVER)
    export NAPROCHE_FORMALIZATIONS=/path/to/parent   # the folder containing "wiedijk"
    cd $NAPROCHE_FORMALIZATIONS/wiedijk
    bash check.sh            # checks what changed since the last run
    bash check.sh --all      # checks everything again

The logs are written to wiedijk/logs, with a .sum file per successfully
checked file for the incremental checking.

5.3 Without Isabelle

Naproche can also be built from its sources (https://github.com/naproche/
naproche, tag naproche-20260903; a Haskell program, see the build
instructions there), and the provers obtained separately: Vampire from
https://github.com/vprover/vampire, E from https://github.com/eprover/eprover.
Then give their paths to naproche_check.py with --naproche, --vampire
and --eprover, or set the four variables of section 5.2 for check.sh.


6. TYPESETTING THE PDFS
-----------------------

Every .ftl.tex file is a LaTeX document that uses latex/naproche.sty and
latex/wiedijk.sty through relative paths. Typeset a file in its own
folder, twice (for the table of contents and references):

    cd wiedijk/theorems
    pdflatex 011-infinitude-of-primes.ftl.tex
    pdflatex 011-infinitude-of-primes.ftl.tex

The result is called 011-infinitude-of-primes.ftl.pdf; the PDFs in this
folder were renamed to 011-infinitude-of-primes.pdf.


7. PRACTICAL NOTES
------------------

  - Prover timing. Each proof step is given to Vampire or E with a time
    limit (10 or 15 seconds, set in the files). Vampire's search
    depends slightly on timing, so on a heavily loaded or slower machine
    a step that normally succeeds can occasionally fail. If a file fails
    at a step that was verified before, check it again, preferably with
    fewer parallel runs.

  - Memory. If Naproche runs out of memory on the largest files, run
    fewer files in parallel. If your Naproche executable accepts GHC
    runtime options, the setting GHCRTS=-c (compacting garbage
    collection) roughly halves its memory use.

  - Editing. A change to a library file affects all files that read it;
    check those again (the scripts do this automatically, since the
    checksum of a file includes all files it reads).

  - Lemma names are referenced in proofs as "(by Name)". Naproche
    silently ignores names that do not exist, so a misspelt reference
    only shows as a step that becomes harder to prove.


8. FURTHER READING
------------------

  - README.md in this folder: the full documentation of the project.
  - The Naproche system: https://naproche.github.io and
    https://github.com/naproche/naproche
  - Freek Wiedijk's list: https://www.cs.ru.nl/~freek/100/
