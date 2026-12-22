# The Turán number of K_{r,r} on 2r+3 vertices

Fernando Moreno Ruiz, 22 December 2026. The paper is `paper.tex` (and `paper.pdf`).

## Result

Let m'(r) be the minimum number of edges of a graph H on 2r+3 vertices whose complement has no K_{r,r}. Then ex(2r+3; K_{r,r}) = C(2r+3, 2) − m'(r). Put

    ψ(r) = min{ s : ⌊s²/4⌋ ≥ r+3 } = ⌈2√(r+3)⌉.

- **Theorem 1 (computation).** For 2 ≤ r ≤ 8:

  | r | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  |---|---|---|---|---|---|---|---|
  | m'(r) | 12 | 12 | 14 | 15 | 16 | 18 | 19 |
  | ex(2r+3; K_{r,r}) | 9 | 24 | 41 | 63 | 89 | 118 | 152 |
  | extremal graphs (up to isomorphism) | 5 | 3 | 23 | 22 | 5 | 645 | not counted |

  The case r = 8 was computed by the independent referee only.
- **Theorem 2 (proved for every r ≥ 3).** m'(r) ≤ r + 4 + ψ(r), that is, ex(2r+3; K_{r,r}) ≥ C(2r+3, 2) − r − 4 − ⌈2√(r+3)⌉. The proof is an explicit construction: a subdivided prism C_k □ K₂ with k = ⌊ψ/2⌋+1, plus isolated vertices.
- **Conjecture.** m'(r) = r + 4 + ψ(r) for every r ≥ 3. It holds for 3 ≤ r ≤ 8. For r = 2 the value is ex(7; C₄) = 9, one less than the formula gives.

**Context.**
- This is the case after n = 2r+2, which is settled in a companion paper: ex(2r+2; K_{r,r}) = C(2r+2, 2) − r − 2 − φ(r) with φ(r) = 2√(r/3) + O(1).
- For n ≤ 2r+1 the values are in the working report at https://erdosproblemaday.com/report/714.
- Like the companion paper, this is a finite-n result and does not address the asymptotic question of Erdős Problem #714.

**What is missing for the lower bound** (paper, §6).
- A proof of Conjecture 12 (robust components under three deletions). It has been tested on all connected graphs with at most 9 vertices and some with 10 or 11, without a violation.
- An argument for the valid graphs without a giant component. Such graphs do occur among the extremal graphs for r = 3, 4, 5, 7.

## What is proof and what is computation

| Claim | Status | Where |
|---|---|---|
| Upper bound m'(r) ≤ r+4+ψ(r), every r ≥ 3 | proved | paper §3: prism lemma (Lemma 8) and loss bound (Proposition 9) |
| The construction is valid | also computed for 3 ≤ r ≤ 100 with the exact criterion; by the referee for r ≤ 77 | `logs/construction_r3-100.log`, `referee/` |
| m'(r) for r ≤ 7 | exhaustive computation with two different checkers that agree | paper §4, `logs/exhaustive_*.log` |
| m'(r) for r ≤ 8 | the referee's own exhaustive computation, with no reduction | `referee/mis_r*.log` |
| Structure of the extremal graphs | computed | paper §5, `logs/structure.log` |
| Conjecture 12 | conjecture; tested on small graphs | paper §6, `logs/lemma5.log` |
| Lower bound for r ≥ 9 | open | paper §6 |

## Reproducing

Requirements:
- a C compiler (`cc`) and a C++ compiler (`c++`);
- `python3` (standard library only);
- nauty's `geng` on the PATH, or `GENG=/path/to/geng`.

```
GENG=/path/to/geng ./run_checks.sh          # about 30 seconds
FULL=1 GENG=/path/to/geng ./run_checks.sh   # adds r = 6 (about 30 s) and r = 7 (about 15 min)
```

The script compiles the three C/C++ programs into `build/`, writes its output to `out/` and compares it with the expected logs in `logs/`.

| Step | What it does | Log |
|---|---|---|
| construction_r3-60 | builds the graph of Theorem 2 for r = 3..60, checks the assertions of §3, the exact criterion and the giant component ≥ r+1 | `construction_r3-60.log` |
| construction_cross | the same graphs through `m2r3` (r ≤ 14) and `directo` (r ≤ 10) | `construction_cross.log` |
| lemma5 | Conjecture 12 on all connected graphs with at most 9 vertices, and on those with 10 vertices and at most 16 edges or 11 vertices and at most 15 edges | `lemma5.log` |
| exhaustive_r2-5 | for r = 2..5, no valid graph with m'(r) − 1 edges, and the list of valid graphs with m'(r) edges, which must equal `witnesses/` | `exhaustive_r2-5.log` |
| structure | the classification of §5 for r = 2..7 | `structure.log` |

With `FULL=1` the exhaustive search also runs for r = 6 and r = 7 (`exhaustive_r6.log`, `exhaustive_r7.log`). The expected `exhaustive_r7.log` comes from a run of the same programs.

`logs/construction_r3-100.log` and `witnesses/construction_r3-100.g6` come from the longer run `python3 code/construccion.py 3 100 --g6 ...`, which takes about 100 s.

## Files

- `paper.tex`, `paper.pdf`: the paper.
- `code/m2r3.cpp`: validity checker using the criterion of Lemma 5: for every 3-set D, a subset sum over the component orders of H − D. It reads graph6 graphs without isolated vertices and pads them to 2r+3 vertices.
- `code/directo.c`: a second checker that does not use components. For every r-set A, it checks that fewer than r vertices outside A have no neighbour in A.
- `code/busca.sh`: exhaustive search for one r. It runs `geng -d1` with r+4 ≤ f ≤ min(2r+3, 2e), passes every graph through both checkers and reports any disagreement.
- `code/construccion.py`: the construction of Theorem 2, exactly as in §3, with its checks. It writes graph6, including the long-header form for 63 or more vertices.
- `code/lema5p.c`: test of Conjecture 12.
- `code/structure.py`: the classification of §5.
- `witnesses/valid_r{r}_e{m}.g6`: all valid graphs F with m'(r) edges for r = 2..7, up to isomorphism, in graph6. H is F plus 2r+3−|F| isolated vertices.
- `witnesses/construction_r3-100.g6`: the graph F of Theorem 2 for r = 3..100, one line per r. Here too H is F plus isolated vertices.
- `logs/`: expected output.
- `referee/`: the independent referee's programs and logs (see `referee/README.md`).

## How this was produced

This work was produced with AI agents: Claude Opus, running in Claude Code.
- One agent ran the exhaustive search for r ≤ 7 with two checkers, found the construction and the proof of Theorem 2, and wrote the programs.
- A second, independent agent acted as referee.
  - It wrote its own checker before reading ours and repeated the search for r ≤ 7 over all graphs on 2r+3 vertices, with no reduction. It extended the search to r = 8.
  - It checked the construction for r ≤ 77 and the prism lemma by brute force.
  - It re-derived the case analysis of the loss bound, which is now written out in full.
  - It found no error in Theorems 1 and 2.
- A third agent, reading the submission as a reviewer would, repeated the search for r ≤ 8 with its own checker and re-derived the loss bound. It pointed to the Zarankiewicz tables of Collins, Riasanovsky, Wallace and Radziszowski (arXiv:1604.01257): their value z(9;3) = 49 already gives ex(9; K_{3,3}) ≤ 24, so r = 3 follows from the literature; for r = 4, 5, 6 their tables give only 43, 66, 92.

The human author chose to publish the result and did not check the proofs or the computations by hand.
