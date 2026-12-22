#!/usr/bin/env python3
"""Offline stdlib-only verifier for Track 01 Contact Seams vs 1-Bit Universal Minimal Sheaf."""
from __future__ import annotations

import json
from pathlib import Path

SHEAF = Path(__file__).resolve().parent.parent


def main() -> None:
    d = json.loads((SHEAF / "results" / "contact_seams_results.json").read_text(encoding="utf-8"))
    assert d["certifies_zero_unknowns"] is False
    assert (SHEAF / "media" / "contact_seams_vs_1bit_proof.png").exists()
    assert d["CS_T1_antonym_fec"]["eo"]["prefix_1bit_ridge_rate"] == 1.0
    assert d["CS_T1_antonym_fec"]["en"]["prefix_1bit_ridge_rate"] == 0.0
    assert d["CS_T2_correlative_aliasing"]["eo_vs_en_collision_ratio"] > 40.0
    assert d["CS_T2_correlative_aliasing"]["eo_vs_es_collision_ratio"] > 90.0
    assert d["CS_T4_ud_final_char_pos"]["esperanto_prago"]["frac_types_final_char_flips_POS"] > d["CS_T4_ud_final_char_pos"]["spanish_gsd"]["frac_types_final_char_flips_POS"] * 2.5
    assert d["CS_T5_bangor_miami_spanglish"]["poplack_free_morpheme_bound_splits"] == 0
    assert d["CS_T5_bangor_miami_spanglish"]["func_matrix_purity"] > d["CS_T5_bangor_miami_spanglish"]["content_bolt_purity"]
    assert d["CS_T5_bangor_miami_spanglish"]["p_perm"] < 0.05
    assert d["CS_T6_sign_union_3_plus_5"]["adjunction_exact"] is True and d["CS_T6_sign_union_3_plus_5"]["fibered_union_3_plus_5_dim"] == 8
    print("VERIFY_CONTACT_SHEAF_OK | CS-T1..T6 PASS | poplack_splits=0 | sign_union=3+5=8")


if __name__ == "__main__":
    main()
