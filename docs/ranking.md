# Rankings

Every screened structure gets a score between 0 and 1 for three tasks, and a rank (1 = best).
The gap used is the HSE06 gap once `hse_results.csv` has been merged, otherwise the ML prediction
`mu ± sigma`.

## Terms

* **Pathway term** `P = 0.5·overall_dim/3 + 0.3·through_bond_dim/3 + 0.1·[d-pi metals] + 0.1·[metal chain]`
* **Mass term** `M = 1/(1 + m*)` with `m*` the lighter of the hole and electron conductivity masses
  (`0.5` until HSE06 masses exist)
* **Optimistic gap** `g = max(0, mu - kappa·sigma)` when `explore=True` (default, `kappa = 1`), else `mu`

## Scores

| Task | Score |
|---|---|
| conductor | `0.5·exp(-g/0.5 eV) + 0.35·P + 0.15·M` |
| photocatalyst | `0.5·Pr(1.8 ≤ gap ≤ 2.8 eV) + 0.3·A + 0.2·P`, where `Pr` uses `N(mu, sigma)` and `A = 1/(1+exp(-d/0.1 eV))` from the alignment driving force `d` (0.5 until band edges exist) |
| support | `0.4·exp(-g/0.3 eV) + 0.4·overall_dim/3 + 0.2·S`, where `S = 1` if reticore finds a metal-anchoring pocket |

All constants live in `framegap.rank.RankingWeights`:

```python
from framegap.rank import RankingWeights, rank
w = RankingWeights(photo_window=(1.6, 3.0), photo_task="co2_to_co", explore=False)
rank(rows, w)
```

## Choosing structures for HSE06

`select_for_hse(rows, n)` takes the best remaining structure of each task in turn until `n` are
picked, so every task is represented and no structure is computed twice. With `explore=True`,
uncertain candidates are pulled forward, which is what an active screen wants: the checked set
then also improves the model when it is used for fine-tuning.
