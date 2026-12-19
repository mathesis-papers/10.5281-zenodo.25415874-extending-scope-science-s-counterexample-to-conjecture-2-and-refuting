# Extending SCOPE Science's counterexample to Conjecture 2 and refuting Conjecture 3 of Grytczuk, Pawlik and Pleszczyński on shuffle squares

**Authors:** Haobo Ma, Wenlin Zhang

We extend SCOPE Science's counterexample 00011022 (12 October 2026, Shortest counterexamples, Proof) to Conjecture 2 of Grytczuk, Pawlik and Pleszczyński (arXiv:2308.13882v2, §2.3, p. 7), which says that every even ternary word is a dihedral shuffle square. Earlier families of Parslow, aarushvan and jeanmoder lengthen the initial run of zeros to reach every even length from eight onward. The same cyclic adjacency obstruction applied to a growing final run of twos gives the new family 000110 2^{2m} for m≥1. jeanmoder found that the shortest ternary abelian-square counterexample has length ten. We give ternary abelian-square counterexamples at every even length from ten onward. Conjecture 3 of the same paper, first refuted with eight letters, fails for every alphabet of size at least five by a counting bound.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25415875](https://doi.org/10.5281/zenodo.25415875)
- Concept DOI: [https://doi.org/10.5281/zenodo.25415874](https://doi.org/10.5281/zenodo.25415874)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [grytczuk-pawlik-pleszczynski-dihedral-shuffle-squares](https://mathesis-omega-research.apps.chrono-ai.fun/papers/grytczuk-pawlik-pleszczynski-dihedral-shuffle-squares?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Extending SCOPE Science's counterexample to Conjecture 2 and refuting Conjecture 3 of Grytczuk, Pawlik and Pleszczyński on shuffle squares. Mathesis, version 3. https://doi.org/10.5281/zenodo.25415875

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S1/Words/DihedralTernaryCounterexample.lean#L55) | No public receipt |
| Theorem (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S1/Words/DihedralTernaryCounterexample.lean#L55) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S1/Words/DihedralTernaryCounterexample.lean#L55) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9d2636e59eab5299077dea39f94d04b45c3b470f/D5/S1/Words/DihedralTernaryCounterexample.lean#L55) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
