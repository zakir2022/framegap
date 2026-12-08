# Command line

Generated from `framegap <command> --help` by `scripts/make_cli_docs.py`.

```text
usage: framegap [-h] [--version]
                {check,pathway,featurize,train,finetune,screen,bundle,parse,collect,compare,rerank,edges,fetch} ...

Command-line interface.

Typical workflow::

    framegap featurize qmof/relaxed_structures -o qmof_features.csv
    framegap train qmof_features.csv --qmof qmof/ --target hse06 -o gap_model.joblib
    framegap screen CURATED-COFs/cifs --model gap_model.joblib -o screen.csv
    framegap bundle screen.csv --structures CURATED-COFs/cifs -n 75 -o hse_bundle
    # ... run hse_bundle/submit_all.sh on the cluster ...
    framegap collect hse_bundle -o hse_results.csv
    framegap compare screen.csv hse_results.csv
    framegap rerank screen.csv hse_results.csv -o screen_final.csv

positional arguments:
  {check,pathway,featurize,train,finetune,screen,bundle,parse,collect,compare,rerank,edges,fetch}
    check               sanity-check structure files
    pathway             classify the conduction pathway of structures
    featurize           descriptors and pathways for a folder of structures
    train               train the band-gap model
    finetune            fine-tune a trained model on new labelled structures
    screen              predict gaps and rank a folder (or a features CSV)
    bundle              write HSE06 job bundles for the top hits
    parse               parse one finished job folder
    collect             parse every job of a bundle into a CSV
    compare             ML vs HSE: MAE and rank correlation
    rerank              merge HSE06 results into a screen and rank again
    edges               band alignment for given band edges (eV vs vacuum)
    fetch               download a dataset

options:
  -h, --help            show this help message and exit
  --version             show program's version number and exit
```

## `framegap check`

```text
usage: framegap check [-h] structures [structures ...]

positional arguments:
  structures

options:
  -h, --help  show this help message and exit
```

## `framegap pathway`

```text
usage: framegap pathway [-h] [--json] structures [structures ...]

positional arguments:
  structures

options:
  -h, --help  show this help message and exit
  --json
```

## `framegap featurize`

```text
usage: framegap featurize [-h] [-o OUTPUT] [-j JOBS] [--limit LIMIT] [--no-sites] folder

positional arguments:
  folder

options:
  -h, --help           show this help message and exit
  -o, --output OUTPUT
  -j, --jobs JOBS
  --limit LIMIT
  --no-sites           skip anchoring-site counts (reticore.sites)
```

## `framegap train`

```text
usage: framegap train [-h] [--qmof QMOF] [--target TARGET] [--labels LABELS] [--id-col ID_COL]
                      [--label-col LABEL_COL] [-o OUTPUT] [--members MEMBERS] [--seed SEED]
                      [--cv CV]
                      features

positional arguments:
  features

options:
  -h, --help            show this help message and exit
  --qmof QMOF           QMOF folder (with qmof.csv)
  --target TARGET       QMOF target: pbe, hse06, hse06*, hle17
  --labels LABELS       CSV with your own gaps
  --id-col ID_COL
  --label-col LABEL_COL
  -o, --output OUTPUT
  --members MEMBERS
  --seed SEED
  --cv CV               k-fold cross-validation before the final fit
```

## `framegap finetune`

```text
usage: framegap finetune [-h] [--qmof QMOF] [--target TARGET] [--labels LABELS] [--id-col ID_COL]
                         [--label-col LABEL_COL] [--weight WEIGHT] [-o OUTPUT]
                         model features

positional arguments:
  model
  features

options:
  -h, --help            show this help message and exit
  --qmof QMOF           QMOF folder (with qmof.csv)
  --target TARGET       QMOF target: pbe, hse06, hse06*, hle17
  --labels LABELS       CSV with your own gaps
  --id-col ID_COL
  --label-col LABEL_COL
  --weight WEIGHT
  -o, --output OUTPUT
```

## `framegap screen`

```text
usage: framegap screen [-h] [--model MODEL] [-o OUTPUT] [-j JOBS] [--limit LIMIT] [--no-sites]
                       [--exploit] [--kappa KAPPA] [--photo-task PHOTO_TASK] [--compact]
                       source

positional arguments:
  source                folder of structures or a CSV from 'featurize'

options:
  -h, --help            show this help message and exit
  --model MODEL
  -o, --output OUTPUT
  -j, --jobs JOBS
  --limit LIMIT
  --no-sites
  --exploit             rank on mean gaps, not optimistic bounds
  --kappa KAPPA
  --photo-task PHOTO_TASK
  --compact             leave descriptor columns out of the CSV
```

## `framegap bundle`

```text
usage: framegap bundle [-h] --structures STRUCTURES [-n N] [--names NAMES [NAMES ...]] [-o OUTPUT]
                       [--functional {hse06,hse06*}] [--relax] [--no-bands]
                       [--hse-bands {auto,yes,no}] [--primitive] [--kdensity KDENSITY]
                       [--cluster CLUSTER]
                       screen

positional arguments:
  screen                CSV from 'screen'

options:
  -h, --help            show this help message and exit
  --structures STRUCTURES
                        folder with the structure files
  -n N                  number of structures (round-robin over tasks)
  --names NAMES [NAMES ...]
                        explicit structure names instead of the top n
  -o, --output OUTPUT
  --functional {hse06,hse06*}
  --relax               add a PBE-D3 relaxation step
  --no-bands            skip band paths (no effective masses)
  --hse-bands {auto,yes,no}
                        also put the band path in the hybrid run (auto: cells of up to 60 atoms)
  --primitive           reduce each structure to its primitive cell first (needs spglib)
  --kdensity KDENSITY
  --cluster CLUSTER     JSON with scheduler settings (see ClusterConfig)
```

## `framegap parse`

```text
usage: framegap parse [-h] [--ph PH] job

positional arguments:
  job

options:
  -h, --help  show this help message and exit
  --ph PH
```

## `framegap collect`

```text
usage: framegap collect [-h] [-o OUTPUT] [--ph PH] bundle

positional arguments:
  bundle

options:
  -h, --help           show this help message and exit
  -o, --output OUTPUT
  --ph PH
```

## `framegap compare`

```text
usage: framegap compare [-h] [--pred-key PRED_KEY] [--ref-key REF_KEY] screen hse

positional arguments:
  screen
  hse

options:
  -h, --help           show this help message and exit
  --pred-key PRED_KEY
  --ref-key REF_KEY
```

## `framegap rerank`

```text
usage: framegap rerank [-h] [-o OUTPUT] [--photo-task PHOTO_TASK] screen hse

positional arguments:
  screen
  hse

options:
  -h, --help            show this help message and exit
  -o, --output OUTPUT
  --photo-task PHOTO_TASK
```

## `framegap edges`

```text
usage: framegap edges [-h] [--ph PH] vbm cbm

positional arguments:
  vbm
  cbm

options:
  -h, --help  show this help message and exit
  --ph PH
```

## `framegap fetch`

```text
usage: framegap fetch [-h] {qmof,core-mof-2024,curated-cofs} dest

positional arguments:
  {qmof,core-mof-2024,curated-cofs}
  dest

options:
  -h, --help            show this help message and exit
```
