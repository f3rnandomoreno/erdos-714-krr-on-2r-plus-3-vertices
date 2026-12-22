# Referee's programs

These files were written by a separate AI agent acting as an independent referee. It wrote them before it read the author's programs (`../code/`). Comments and output are in Spanish. The files are reproduced unchanged.

## Exhaustive search

`arb_check.c` is the referee's own validity checker. It reads graph6 graphs on exactly n = 2r+3 vertices. H is accepted when |N_H[A]| ≥ r+4 for every r-set A, which holds exactly when the complement of H contains no K_{r,r}. The checker is a depth-first search over r-sets A, pruned by monotonicity. A `brute` mode without pruning was used as a control for r = 2, 3.

It does not use the component criterion, nor the reduction t ≤ r−1, f ≥ r+4 used in `../code/busca.sh`. Each run passed all graphs with exactly 2r+3 vertices and e edges, isolated vertices included, through the checker:

```
geng -q n e:e | arb_check r
```

| Log | What it shows |
|---|---|
| `mis_r2_r3.log`, `mis_r4_r5.log`, `mis_r6.log`, `mis_r7.log` | For r = 2..7: no valid graph with m'(r)−1 edges, and 5, 3, 23, 22, 5, 645 valid graphs with m'(r) edges. |
| `mis_r8.log` | None of the 236 007 973 graphs with 19 vertices and 18 edges is valid, so m'(8) ≥ 19. |

`val_r8_e18.g6` is the corresponding empty output. The referee also compared canonical forms (nauty's `labelg`) and found its sets of extremal graphs identical to `../witnesses/` for r ≤ 7.

## Construction and loss bound

- `arb_constr.py`: the referee's own implementation of the construction of Theorem 2, with the parametrization x = ⌊s/2⌋, y = ⌈s/2⌉ ((3, 2) for r = 3). Its validity is tested with the exact 3-set criterion.
  - `constr_rr.log` covers r = 3..30 and `constr_rr_31_120.log` covers r = 31..77, where the run was stopped. All are valid, with r+4+ψ(r) edges, and the smallest giant component is exactly r+1.
  - `arb_constr_g6.py` and `pad.py` export the graphs to graph6. `constr_cruce_rsets.log` passes them through `arb_check` for r = 3..14: all valid.
- `arb_constr_rand.sh`, `constr_rand.log`: random admissible distributions of the subdivision vertices (every star ≤ y−2), 5 seeds, r = 3..30.
  - All 123 graphs that were built are valid.
  - The 17 lines ending in `NO` are cases where the random filling got stuck before placing all subdivision vertices. No graph was built in those cases.
- `arb_quitar_arista.py`, `quitar_arista.log`: deleting any single edge of the construction destroys validity, for 3 ≤ r ≤ 25.
- `arb_lemaP.py`, `lemaP.log`:
  - Lemma 8 (the prism lemma) by brute force over all X ⊆ V and Y ⊆ E with |X|+|Y| ≤ 3, for k = 4..12: no failure. For k = 3 there are 13 failures, which is why k ≥ 4 is needed.
  - The loss bound of Proposition 9 over all distributions with every star ≤ c, for (k, c) = (4, 0..3) and (5, 1). The largest loss is exactly c+1, so the bound is attained.
