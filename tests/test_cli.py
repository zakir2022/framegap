import csv

from ase.io import write

from framegap.cli import main


def test_cli_end_to_end(tmp_path, structures, capsys):
    cifs = tmp_path / "cifs"
    cifs.mkdir()
    for name in ("graphite", "ni_sheet", "benzene_stack"):
        write(cifs / f"{name}.cif", structures[name])
    assert main(["check", str(cifs / "graphite.cif")]) == 0
    assert main(["pathway", str(cifs / "graphite.cif")]) == 0
    assert "through-bond" in capsys.readouterr().out
    feats = tmp_path / "f.csv"
    assert main(["featurize", str(cifs), "-o", str(feats), "-j", "1"]) == 0
    rows = list(csv.DictReader(open(feats)))
    assert {r["name"] for r in rows} == {"graphite", "ni_sheet", "benzene_stack"}
    assert all(r["error"] == "" for r in rows)

    # a hand-made screen file is enough to write a bundle
    screen = tmp_path / "screen.csv"
    with open(screen, "w", newline="") as fh:
        w = csv.DictWriter(fh, ["name", "ml_gap", "rank_conductor", "rank_photocatalyst", "rank_support"])
        w.writeheader()
        w.writerow({"name": "graphite", "ml_gap": 0.1, "rank_conductor": 1, "rank_photocatalyst": 2, "rank_support": 1})
        w.writerow({"name": "ni_sheet", "ml_gap": 1.9, "rank_conductor": 2, "rank_photocatalyst": 1, "rank_support": 2})
    b = tmp_path / "bundle"
    assert main(["bundle", str(screen), "--structures", str(cifs), "-n", "2", "-o", str(b)]) == 0
    assert (b / "graphite" / "run.sh").exists() and (b / "ni_sheet" / "run.sh").exists()
    assert main(["collect", str(b), "-o", str(tmp_path / "hse.csv")]) == 0
    assert main(["edges", "-5.9", "-3.6"]) == 0
    assert "O2/H2O" in capsys.readouterr().out


def test_cli_train_finetune_screen(tmp_path, structures):
    cifs = tmp_path / "cifs"
    cifs.mkdir()
    for name in ("graphite", "ni_sheet", "benzene_stack", "graphene", "polyene"):
        write(cifs / f"{name}.cif", structures[name])
    feats = tmp_path / "f.csv"
    assert main(["featurize", str(cifs), "-o", str(feats), "-j", "1"]) == 0
    rows = list(csv.DictReader(open(feats)))
    copies, labels = [], tmp_path / "labels.csv"
    with open(labels, "w") as fh:
        fh.write("name,gap\n")
        for k in range(3):
            for r in rows:
                copies.append({**r, "name": f"{r['name']}_{k}"})
                fh.write(f"{r['name']}_{k},{0.5 + k}\n")
    train = tmp_path / "train.csv"
    with open(train, "w", newline="") as fh:
        w = csv.DictWriter(fh, list(copies[0]))
        w.writeheader()
        w.writerows(copies)
    m = tmp_path / "m.joblib"
    assert main(["train", str(train), "--labels", str(labels), "--label-col", "gap", "-o", str(m),
                 "--members", "2", "--cv", "3"]) == 0
    assert m.exists() and m.with_suffix(".cv.json").exists()
    assert main(["finetune", str(m), str(train), "--labels", str(labels), "--label-col", "gap"]) == 0
    out = tmp_path / "screen.csv"
    assert main(["screen", str(feats), "--model", str(m), "-o", str(out), "--compact"]) == 0
    srows = list(csv.DictReader(open(out)))
    assert all(r["ml_gap"] and r["rank_conductor"] for r in srows)
    assert "en_pauling_mean" not in srows[0]
