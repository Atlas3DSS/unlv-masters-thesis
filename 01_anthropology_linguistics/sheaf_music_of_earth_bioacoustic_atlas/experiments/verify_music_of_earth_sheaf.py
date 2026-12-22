#!/usr/bin/env python3
"""Pure-stdlib offline verifier for Track 01 Music & Light of Earth Sheaf."""

from __future__ import annotations

import json
from pathlib import Path

SHEAF_DIR = Path(__file__).resolve().parent.parent
RES_PATH = SHEAF_DIR / "results" / "music_of_earth_results.json"
PINS_PATH = SHEAF_DIR / "results" / "source_pins.json"
PNG_PATH = SHEAF_DIR / "media" / "music_of_earth_proof.png"


def main() -> None:
    res = json.loads(RES_PATH.read_text(encoding="utf-8"))
    pins = json.loads(PINS_PATH.read_text(encoding="utf-8"))

    assert res["schema_version"] == "music_of_earth_bioacoustic_atlas/v1"
    assert res["certifies_zero_unknowns"] is False
    assert res["toggle_off_max_abs_err"] == 0.0
    assert len(pins) == 8 and len(res["clips"]) == 8

    t1 = res["moe_t1_acoustic_niche"]
    assert t1["n_recordings"] == 8 and t1["n_pairs"] == 28
    assert t1["off_diagonal_spectral_cosine_median"] < 0.10
    assert t1["pairs_below_0_20_overlap"] >= 20

    t2 = res["moe_t2_flat_frontend_erasure"]
    assert t2["max_speech_ker_erased_pct"] > 90.0
    by_slug = {c["slug"]: c for c in res["clips"]}
    assert by_slug["08_sperm_whale_clicks"]["speech_band_ker_erased_pct"] > 94.0
    assert by_slug["04_hermit_thrush"]["speech_band_ker_erased_pct"] > 80.0
    assert by_slug["03_humpback_whale"]["speech_band_ker_erased_pct"] > 48.0
    assert by_slug["07_nightingale"]["sub80hz_field_rumble_pct"] > 75.0
    assert by_slug["07_nightingale"]["speech_band_ker_erased_pct"] < 10.0

    t3 = res["moe_t3_biophotonic_and_polarization"]
    assert t3["pelagic_bioluminescent_fraction_pct"] == 76.0
    assert t3["spectral_overlaps"]["deepsea_475nm_vs_malacosteus_705nm"] < 0.001
    assert t3["polarization_ker_pi_rgb"]["cuttlefish_linear_stokes_captured_by_rgb_pct"] == 0.0
    assert t3["polarization_ker_pi_rgb"]["stomatopod_circular_stokes_captured_by_rgb_pct"] == 0.0

    t4 = res["moe_t4_deep_time_orphan_charts"]
    assert t4["zero_receiver_unarchived_mutual_info_bits"] == 0.0
    assert abs(t4["zero_receiver_unarchived_map_error_rate"] - 0.9375) < 1e-6
    assert t4["zero_receiver_paired_archive_map_error_rate"] < 0.05

    t5 = res["moe_t5_calls_to_action_and_sovereignty"]
    assert t5["n_groups"] == 7 and len(t5["stewardship_regimes"]) == 3
    assert {"CARE", "OCAP", "AIATSIS", "ICIP"} <= set(t5["sovereignty_frameworks"])
    assert PNG_PATH.stat().st_size > 20000

    print(
        f"VERIFY_MUSIC_OF_EARTH_SHEAF_OK | clips=8 | niche_med_cos={t1['off_diagonal_spectral_cosine_median']} | "
        f"max_speech_ker={t2['max_speech_ker_erased_pct']}% | cos_475_705={t3['spectral_overlaps']['deepsea_475nm_vs_malacosteus_705nm']} | "
        f"rgb_pol=0.0% | orphan_err={t4['zero_receiver_unarchived_map_error_rate']} | toggle_off=0.0"
    )


if __name__ == "__main__":
    main()
