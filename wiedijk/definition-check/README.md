# Existence and uniqueness for the definitions by description

A definition of the form "`$t$` is a N `$v$` such that P" gives Naproche two
axioms: `t` is a N with P, and every N with P is equal to `t`. Naproche does
not ask for a proof that there is exactly one such N. If there is none, or more
than one, the axioms are contradictory, and everything can be proved.

The library has 581 definitions of this form. 58 of them define "the class of
all x such that ..." and are sound by their form. For the other 523, existence and
uniqueness are proved, 1,046 lemmas:

* 336 are lemmas of the library itself, or hold by the form of the definition
  ("`v` = term").
* 710 are proved in the 225 files of this folder, with the names
  `<Definition>Existence` and `<Definition>Uniqueness`.

`INDEX.tsv` says for every definition where the two lemmas are.

## The files

`definition-check/NAME.ftl.tex` belongs to the library file or theorem NAME. It
reads the same files and repeats the statements of NAME without their proofs
(they are proved in NAME). The two lemmas stand directly before the definition,
so the definition is not available in their proofs. Only these lemmas are
proved in the file. `character-totals`, `048-dirichlets-theorem`
and `plane-swap` read fewer files, to save memory or time.

The files are checked like all others, by `python3 run_check.py` in the folder
`isabelle-check`, or in Isabelle/jEdit.

## After a change of the library

`python3 check_texts.py` compares the texts of this folder with the library. It
names every definition by description that is new or has been changed.
