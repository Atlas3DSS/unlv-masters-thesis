#!/usr/bin/env python3
"""Offline stdlib-only verifier for Track 01B 6-Category x 30-Instrument PhD Acoustic Atlas Sheaf."""
from __future__ import annotations

import json
from pathlib import Path

SHEAF = Path(__file__).resolve().parent.parent


def main() -> None:
    d = json.loads((SHEAF / "results" / "instrument_atlas_fingerprints.json").read_text(encoding="utf-8"))
    assert d["certifies_zero_unknowns"] is False
    assert d["n_instruments"] == 30 and d["n_families"] == 6
    insts = d["instruments"]
    assert len(insts) == 30
    fams = {v["family"] for v in insts.values()}
    assert fams == {"strings", "woodwinds", "brass", "plucked_struck", "percussion", "world_and_extended"}
    for k, v in insts.items():
        assert len(v["phd_lineage"]) >= 2, f"Missing PhD lineage: {k}"
        assert v["sovereignty_scope"], f"Missing sovereignty scope: {k}"
    # Anti-horn-collapse & world-physics separation invariants
    assert insts["violin"]["pct_2000_4500hz"] > insts["horn"]["pct_2000_4500hz"] * 40.0
    assert insts["didgeridoo"]["signature_band_pct"] > 25.0
    assert insts["sitar"]["signature_band_pct"] > 35.0
    assert insts["khoomei_overtone_voice"]["signature_band_pct"] > 70.0
    assert (SHEAF / "media" / "play_sound_etudes_showcase.png").exists()
    print("VERIFY_INSTRUMENT_ATLAS_SHEAF_OK | families=6 | instruments=30 | violin_vs_horn>40x | world_physics PASS")


if __name__ == "__main__":
    main()
