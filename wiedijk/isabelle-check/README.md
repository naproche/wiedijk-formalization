# Check with Isabelle 2026

All 780 files of the library (131,149 goals) and the 225 files of the folder
`definition-check` (1,982 goals) were checked with the programs of the Isabelle
2026 application for macOS: Naproche `naproche-20260903`, E 3.2.5-ho and
Vampire 4.8. Every file is verified. `REPORT.md` names the computer and the
programs with their checksums, and gives the result, the number of goals, the
time and the memory for every file.

* **How:** every file in its own Naproche run from the command line, with
  Naproche's default options. The files themselves choose the prover and the
  time limits. A file brought in by `[read ...]` is parsed and trusted there; it
  is checked in its own run. The files were not opened one by one in
  Isabelle/jEdit.
* **When:** on a MacBook Pro (M2 Pro, 32 GB), six runs at a time. The first run
  of all files, 26/27 December 2026, took 15 h 17 min. Then eight wrong
  definitions were corrected, and all files that
  read a changed file were checked again, together with the new folder
  `definition-check`, on 28 to 31 December. The report counts for each file the run
  of its present text.
* **Repetitions:** `real-characters`, `euler-inequality` and `cotangent-weights`
  failed at one step and were verified when they were run again. Five files
  failed repeatedly and were changed: `step-pairs`, `isoperimetric-normal`,
  `lindeberg-step` and `definition-check/plane-swap` (steps that were too large for the
  provers) and `wirtinger-weights` (a missing assumption).
* **Crashes:** six calls of Vampire ended without any output and were started
  again with the same task by the script.

| File | Contents |
|---|---|
| `REPORT.md` | result of the check |
| `run_check.py` | the script; `python3 run_check.py --help` |
| `estimates.tsv` | measured times and sizes, with which the script orders the files |

To repeat the check, install Isabelle 2026, start it once, and run
`python3 run_check.py` in this folder (`--try` checks eight small files). The
script finds Isabelle by itself on macOS; otherwise use `--isabelle PATH`. It can be
stopped with Ctrl-C and continued with the same command. The folder above must
be called `wiedijk`.
