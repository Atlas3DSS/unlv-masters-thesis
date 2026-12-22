#!/usr/bin/env python3
"""Offline stdlib-only verifier for Track 07 Dicke Lock-In + Folded-IPI + Blind 3D Ocean Subspace Sheaf."""
from __future__ import annotations

import json
from pathlib import Path

SHEAF = Path(__file__).resolve().parent.parent


def main() -> None:
    res = json.loads((SHEAF / "results" / "dicke_folded_ipi_results.json").read_text(encoding="utf-8"))
    pins = json.loads((SHEAF / "results" / "source_pins.json").read_text(encoding="utf-8"))
    assert res["certifies_zero_unknowns"] is False
    assert (SHEAF / "media" / "dicke_folded_ipi_proof.png").exists()
    assert len(pins) == 2
    for key, sub, min_uni in [
        ("DFI_T1_whale_minus12dB", "dicke_folded_ipi", 6.0),
        ("DFI_T2_ant_queen_minus12dB", "dicke_local_queen_fovea", 6.0),
        ("DFI_T3_voice_minus10dB", "dicke_folded_pitch", 1.5),
    ]:
        d = res[key]
        assert d[sub]["si_snr_db"] > d["linear_clipped_boost"]["si_snr_db"] + 14.0
        assert d[sub]["si_snr_db"] > d["universal_broadband_gate"]["si_snr_db"] + min_uni
        assert d[sub]["corr_with_clean"] > 0.75
    t2 = res["DFI_T2_ant_queen_minus12dB"]
    assert t2["dicke_local_queen_fovea"]["corr_with_clean"] > t2["dicke_mismatched_worker_band_ctrl"]["corr_with_clean"] + 0.45
    assert res["DFI_T4_toggle_off"]["toggle_off_exact"] is True
    assert res["DFI_T4_toggle_off"]["blind_toggle_off_exact"] is True
    assert res["DFI_T5_pure_noise_null"]["zero_hallucination_pass"] is True
    t6 = res["DFI_T6_blind_3d_ocean_subspace"]
    assert t6["null_shipping_shrimp_only"]["false_positive_locks"] == 0
    assert t6["on_axis_whale_minus12dB_blind"]["ipi_lock_rate"] == 1.0
    assert t6["on_axis_whale_minus12dB_blind"]["zero_overlap_ipi_vs_null"] is True
    assert t6["on_axis_whale_minus12dB_blind"]["zero_overlap_ici_vs_null"] is True
    assert t6["severe_offaxis_smeared_blind"]["ici_rescue_count_of_10"] >= 6
    assert t6["real_public_domain_buoy"]["ici_z"] >= 4.0
    print("VERIFY_DICKE_SHEAF_OK | DFI-T1..T6 PASS | blind_3d_ocean PASS | toggle_off=0.0")


if __name__ == "__main__":
    main()
