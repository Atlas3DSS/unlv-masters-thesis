#!/usr/bin/env python3
"""Offline S=0 verifier for Track 01 Biological Diphthong & Local-Chart Sheaf (stdlib only)."""
from __future__ import annotations

import json
from pathlib import Path

SHEAF = Path(__file__).resolve().parent.parent


def main() -> None:
    res = SHEAF / "results"
    ant = json.loads((res / "ant_diphthong_results.json").read_text(encoding="utf-8"))
    phe = json.loads((res / "phengaris_interference_results.json").read_text(encoding="utf-8"))
    crs = json.loads((res / "phengaris_crossover_behaviour.json").read_text(encoding="utf-8"))
    wh = json.loads((res / "whale_diphthong_results.json").read_text(encoding="utf-8"))
    pins = json.loads((res / "source_pins.json").read_text(encoding="utf-8"))

    assert pins["certifies_zero_unknowns"] is False and len(pins["sources"]) == 9
    assert (SHEAF / "media" / "ant_diphthong_and_phengaris_proof.png").exists()

    t1 = ant["ANT_T1_directional_error_diphthong"]
    assert t1["n_valid_rows"] == 6540 and t1["scalar_cancellation_fraction"] > 0.95
    assert t1["scalar_sum_dorigo"]["p_perm"] > 0.05 and t1["diphthong_polarity_in_minus_out"]["p_perm"] < 0.001
    assert t1["cv_error_prediction"]["diphthong_2d_vec"]["auroc"] > t1["cv_error_prediction"]["dorigo_scalar_sum"]["auroc"] + 0.08

    t2 = ant["ANT_T2_spatial_bifurcation_dipfold"]
    assert t2["exp1_2x2_spatio_directional"]["from_minus_to_on_arm_minus_stem_interaction"]["p_perm"] < 0.001
    assert t2["exp1_food_quality_modulation"]["train_from"]["ams"]["p_perm"] > 0.5

    t3 = ant["ANT_T3_negative_feedback_ants_vs_beads"]
    assert t3["by_condition"]["Ants"]["inbound_by_occupied"]["p_perm"] < 0.01
    assert t3["by_condition"]["Beads"]["inbound_by_occupied"]["p_perm"] > 0.5

    t4 = ant["ANT_T4_argentine_ant_network_dipfold"]
    assert t4["high_vs_low_quality"]["direct_trails"]["p_perm"] > 0.3
    assert t4["high_vs_low_quality"]["branched_trails"]["p_perm"] < 0.01

    t5 = ant["ANT_T5_curvature_amplification_kinetics"]
    assert t5["arrival_1st_ant_sec"]["p_perm"] > 0.5 and t5["return_travel_times"]["1st_return"]["p_perm"] < 0.001

    fv = phe["T6A_vibroacoustics"]["foveal_feature_collision"]
    for ft in ("stdev", "thirdq", "fpeak", "enfpeak", "percenfpeak", "rms"):
        assert fv[ft]["closer_to"] == "QUEEN"
    assert crs["playback_crossover"]["total"]["sym_gt_allo_wins"] == 19 and crs["playback_crossover"]["total"]["p_perm"] < 0.001
    assert phe["T6C_chc_chemical"]["analysis"]["pre_vs_post_adoption_chemical_camouflage_shift"]["p_perm"] < 0.001

    wt1 = wh["dialogues"]["WHALE_T1_handoff"]
    assert wt1["speakerA_duration_on_handoff"]["p_perm"] > 0.5 and wt1["speakerA_end_stretch_on_handoff"]["p_perm"] < 0.01
    wt2 = wh["dialogues"]["WHALE_T2_dyadic_coupling"]["same_click_count_turn_handoffs"]
    assert wt2["polarity_diphthong_coupling"]["excess_coupling_r"] > 0.10 and wt2["polarity_diphthong_coupling"]["p_perm"] < 0.005
    wt3 = wh["dominica_codas_local_chart"]["strict_date_grouped_unit_chart_cv"]
    assert wt3["1+1+3"]["p_perm_day_level"] > 0.5 and wt3["5R1"]["p_perm_day_level"] > 0.5

    print("VERIFY_BIO_SHEAF_OK | ANT-T1..T6 PASS | WHALE-T1..T2 PASS | WHALE-T3 CLEAN_NULL")


if __name__ == "__main__":
    main()
