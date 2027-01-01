WIEDIJK'S "100 THEOREMS" IN NAPROCHE
====================================

A library of mathematics and, on top of it, formalizations of 99 of the
100 theorems on Freek Wiedijk's list "Formalizing 100 Theorems"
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

  - a library of 668 files that builds the necessary mathematics from
    axioms for classes, sets and the real numbers: natural numbers,
    integers and rationals inside the reals, recursion, finite sums,
    counting, elementary number theory, real analysis (limits, series,
    continuity, derivatives, integrals, exp, sin, cos, pi), complex
    numbers and polynomials, linear algebra, group theory, field
    extensions, formal power series and Puiseux series, plane geometry,
    Tarski's axioms, convex polytopes, graphs on surfaces, measure and
    integration, probability, formal logic, forcing;

  - 112 theorem files with 99 of the 100 theorems. Only number 33, Fermat's
    last theorem, is missing;

  - 225 files in definition-check, which prove existence and uniqueness for
    definitions of the form "t is the N y such that P" (see section 2).

All 1,005 files have been checked with the programs of the Isabelle 2026
application, 133,131 proof goals in total. The report is
isabelle-check/REPORT.md. The files were checked from the command line; they
were not opened one by one in Isabelle/jEdit.

Three theorems use facts that were computed outside Naproche and are stated
as axioms: #32 (four color theorem; one statement about finite lists of
configurations, checked by the programs in computations/032), #93 (birthday
problem) and #98 (Bertrand's postulate).

Further documentation:

  List_of_formalized_theorems.md               
                          the theorems and their formalizations
  lean-comparison.pdf     the formal statements compared with those of
                          the Lean formalizations of the same theorems
  library-catalogue.pdf   the library files ordered by mathematical area,
                          with contents, sizes and the theorems using them


2. CONTENTS OF THE FOLDER
-------------------------

  library/<area>/*.ftl.tex   the library, in the areas basis, set-theory,
                             combinatorics, number-theory, analysis,
                             algebra, geometry, polytopes, graph-theory,
                             logic, forcing
  theorems/NNN-*.ftl.tex     the theorem files (NNN = number on
                             Wiedijk's list; some theorems are split
                             into several files, e.g. 099, 099a, ...)
  definition-check/*.ftl.tex existence and uniqueness for definitions
  *.pdf                      next to every source: its typeset version
  latex/                     naproche.sty (from the Naproche
                             distribution) and wiedijk.sty (macros)
  isabelle-check/            report of the check with Isabelle 2026, and
                             run_check.py, which repeats it
  computations/032/          the computation behind the axiom of #32
  List_of_formalized_theorems.md, lean-comparison.pdf,
  library-catalogue.pdf      documentation

Naproche accepts a definition like "t is the real number y such that P"
without asking whether there is exactly one such y. Unless this is clear
from the form of the definition, existence and uniqueness are proved in
the library or in definition-check; definition-check/INDEX.tsv says where.
No other file reads the files of definition-check.

The files refer to each other by [read ...] instructions with paths of
the form

    [read \path{wiedijk/library/basis/sets.ftl.tex}]

These paths are relative to the folder that CONTAINS this folder, and
they start with "wiedijk". Therefore:

    THE FOLDER MUST BE NAMED "wiedijk".

It is the folder "wiedijk" of the repository

    https://github.com/naproche/wiedijk-formalization

so a clone of the repository can be used as it is.


3. REQUIREMENTS
---------------

  - Naproche together with the provers Vampire and E. The simplest way
    to get all three is Isabelle 2026 (https://isabelle.in.tum.de),
    which contains Naproche as a component. The files were checked with
    the Naproche of Isabelle 2026 (git tag naproche-20260903 of
    https://github.com/naproche/naproche), Vampire 4.8 and E 3.2.5.

  - For the command-line check: Python 3.8 or later (only the standard
    library is used).

  - Memory: most files need up to about 4 GB, the largest about 8 GB. With
    16 GB of RAM check only two or three files at a time.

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

The script isabelle-check/run_check.py runs the Naproche of an Isabelle
application without the Isabelle user interface. It checks each file in its
own Naproche run with Naproche's default options. Files that are brought in
by [read] are parsed and trusted there; they are checked in their own run.

    cd wiedijk/isabelle-check
    python3 run_check.py --try          # trial: eight small files, a few minutes
    python3 run_check.py                # everything
    python3 run_check.py --only 011     # only files whose name contains 011
    python3 run_check.py --status       # the state, from a second terminal window

The script finds Isabelle in the usual places on macOS or through an
"isabelle" command on the PATH. Otherwise give its place:

    python3 run_check.py --isabelle /path/to/Isabelle2026

A full check is long: 15 hours on a MacBook Pro with M2 Pro and 32 GB, with
six runs at a time. It can be stopped with Ctrl-C; the same command continues
it. A file is checked again only if it, a file that it reads, or one of the
programs has changed. Further options:

    -j N           number of runs at a time (default: from the processor)
    --memory N     GB that all runs together may use
    --fresh        forget the results of earlier runs
    --help         all options

The results are written to isabelle-check/results: REPORT.md with the result,
the number of goals, the time and the memory for every file, and one log per
file. REPORT.md in the folder isabelle-check itself is the report of our
check. The script was used on macOS; it is also written for Linux.

To check a single file by hand, in the folder that contains "wiedijk":

    ISA=/Applications/Isabelle2026.app/bin/isabelle
    export NAPROCHE_VAMPIRE=$($ISA getenv -b NAPROCHE_VAMPIRE)
    export NAPROCHE_EPROVER=$($ISA getenv -b NAPROCHE_EPROVER)
    export NAPROCHE_FORMALIZATIONS=$PWD
    $($ISA getenv -b NAPROCHE_EXE) --dialect=tex wiedijk/theorems/011-infinitude-of-primes.ftl.tex


6. TYPESETTING THE PDFS
-----------------------

Every .ftl.tex file is a LaTeX document that uses latex/naproche.sty and
latex/wiedijk.sty through relative paths. Typeset a file in its own
folder, twice (for the table of contents and references):

    cd wiedijk/theorems
    pdflatex 011-infinitude-of-primes.ftl.tex
    pdflatex 011-infinitude-of-primes.ftl.tex

The result is called 011-infinitude-of-primes.ftl.pdf; the PDFs in this
folder were renamed to 011-infinitude-of-primes.pdf. The PDFs in
definition-check have a title that was added when they were typeset.


7. PRACTICAL NOTES
------------------

  - Prover timing. Each proof step is given to Vampire or E with a time
    limit (often 10 or 15 seconds, set in the files). Vampire's search
    depends slightly on timing, so on a heavily loaded or slower machine
    a step that normally succeeds can occasionally fail. If a file fails
    at a step that was verified before, check it again, preferably with
    fewer parallel runs.

  - Memory. If Naproche runs out of memory on the largest files, run
    fewer files in parallel (options -j and --memory). When you check a
    file by hand, the setting GHCRTS=-c (compacting garbage collection)
    roughly halves the memory use; run_check.py does this by itself.

  - Editing. A change to a library file affects all files that read it;
    check those again (run_check.py does this automatically). After a
    change of a definition run also definition-check/check_texts.py.

  - Lemma names are referenced in proofs as "(by Name)". Naproche
    silently ignores names that do not exist, so a misspelt reference
    only shows as a step that becomes harder to prove.


8. FURTHER READING
------------------

  - List_of_formalized_theorems.md in this folder: the theorems, the
    foundations, and the sources of the proofs.
  - The Naproche system: https://naproche.github.io and
    https://github.com/naproche/naproche
  - Freek Wiedijk's list: https://www.cs.ru.nl/~freek/100/
