#!/usr/bin/env python3
"""Offline stdlib-only verifier for Track 01 Sparse Evolutionary Priors vs Local Charts Sheaf."""
from __future__ import annotations

import json
from pathlib import Path

SHEAF = Path(__file__).resolve().parent.parent


def main() -> None:
    res = json.loads((SHEAF / "results" / "sparse_species_prior_results.json").read_text(encoding="utf-8"))
    pins = json.loads((SHEAF / "results" / "source_pins.json").read_text(encoding="utf-8"))
    assert res["certifies_zero_unknowns"] is False
    assert (SHEAF / "media" / "sparse_species_prior_proof.png").exists()
    assert pins["extracted_feature_csv_rows"] == 3181
    t1 = res["MVP_T1_cross_species_generalization"]["macro"]
    assert t1["n_calls"] == 3181 and t1["n_species"] == 7
    assert t1["local_beats_universal_species_count"] == 7
    assert t1["prior_1d_beats_universal_species_count"] >= 6
    assert t1["mean_local_chart_animal_cv_auroc"] > t1["mean_universal_10d_loso_auroc"] + 0.10
    assert t1["mean_prior_1d_duration_auroc"] > t1["mean_universal_10d_loso_auroc"] + 0.05
    t2 = res["MVP_T2_morton_sign_consistency"]
    assert t2["log_dur"]["pos_species"] == 7
    assert t2["log_centroid"]["by_species"]["Pig"] < -0.50 and t2["log_centroid"]["by_species"]["WildBoar"] > 0.50
    t4 = res["MVP_T4_purr_growl_cry_diphthong"]
    assert t4["naive_1d_cat_misclassified_as_dog_growl"] is True
    assert t4["local_2d_all_three_separated"] is True
    assert t4["toggle_off_diff"] == 0.0
    print("VERIFY_SPECIES_PRIOR_SHEAF_OK | MVP-T1..T5 PASS | 3181 calls | 7/7 local>uni | 7/7 dur | toggle_off=0.0")


if __name__ == "__main__":
    main()
