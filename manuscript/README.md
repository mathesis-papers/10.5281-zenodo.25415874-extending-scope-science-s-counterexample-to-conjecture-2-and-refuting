# Extending SCOPE Science's counterexample to Conjecture 2 and refuting Conjecture 3 of Grytczuk, Pawlik and Pleszczyński on shuffle squares

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice. The bibliography is embedded in the source.

Run `python3 verify.py` to check the balanced-split table for `0011201210`, all length-eight ternary abelian squares and the first three members of each counterexample family. The checker uses the Python standard library. See `check.txt` for the expected output.

The Lean declarations [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/5a411a1b154dfa0eaebe97c425049982e515f03c/proofs/arxiv-2308.13882.lean#L41) and [`DihedralTernaryCounterexample.result`](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S1/Words/DihedralTernaryCounterexample.lean#L55) both refute Conjecture 2 using `00011022`.

The declaration [`dihedral_conjecture_false`](https://github.com/aarushvan/math-conjectures/blob/5c2cbddc6682ed7144914dd48d1147ca8cfcd3da/01-dihedral-shuffle-squares/DihedralShuffleDisproof.lean#L559) proves the family with a growing initial run of zeros.

The Lean declaration [`ShufflePermutationCover.result`](https://github.com/the-omega-institute/trureturing/blob/131bffa85f7409708215064b652bafc68b95fcdb/D5/S1/Words/ShufflePermutationCover.lean#L159) refutes Conjecture 3 using eight letters. The note gives a written covering-set bound valid from five letters. The two infinite families and the corollary for symmetries of the whole word have written proofs. The proof for the abelian family uses a finite base case. The abelian minimum also uses the finite check at length eight.

The posing source for both conjectures is [Grytczuk, Pawlik and Pleszczyński, *Variations on shuffle squares*, arXiv:2308.13882v2, §§2.3–2.4, pp. 7–8](https://arxiv.org/pdf/2308.13882v2). The note is licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
