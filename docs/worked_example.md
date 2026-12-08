# Worked example: the top-hits figure

The paper's main figure has three panels:

* **a**, ML band gap against HSE06 band gap for the checked set, with ML error bars;
* **b**, the 20 best conductors after HSE06 re-ranking, coloured by conduction pathway;
* **c**, band edges of the best photocatalysts against the H+/H2, O2/H2O, CO2/CO and CO2/CH4 levels at pH 7.

`examples/top_hits_figure.py` builds it from the two files the workflow produces:

```bash
framegap screen CURATED-COFs/cifs --model gap_model.joblib -o screen.csv --compact
framegap bundle screen.csv --structures CURATED-COFs/cifs -n 75 -o hse_bundle
# ... run on the cluster ...
framegap collect hse_bundle -o hse_results.csv
framegap rerank screen.csv hse_results.csv -o screen_final.csv
python examples/top_hits_figure.py screen_final.csv hse_results.csv -o top_hits.pdf
```

To check the script without cluster results, `python examples/top_hits_figure.py --demo` runs it on
a synthetic bundle (model outputs, marked as such in the figure title). Do not publish the demo
figure.
