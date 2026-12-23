# Build and offline provenance verification rules for unlv-masters-thesis.
#
# Prerequisites:
#   - Offline verification (make verify):
#       * GNU coreutils (sha256sum)
#       * Python >= 3.10 (standard library only; zero external packages)
#   - Optional LaTeX PDF compilation (make pdfs):
#       * TeX Live >= 2023 (xelatex or pdflatex)
#       * Packages: texlive-latex-recommended, texlive-latex-extra,
#         texlive-science, texlive-publishers (for IEEEtran)

PYTHON ?= python3
TEX ?= xelatex
BUILD_DIR ?= build

TEX_SOURCES := \
	01_anthropology_linguistics/CALL_TO_ACTION_KALEIDOSCOPE_HUMAN_PRIOR.tex \
	02_machine_learning/CS_ML_TRACK_PORTFOLIO.tex \
	02_machine_learning/CS_OOO_AXIOM_BREAKS_ADDENDUM.tex \
	03_international_relations/IR_TRACK_PORTFOLIO.tex \
	04_political_science_policy/POLISCI_TRACK_PORTFOLIO.tex \
	05_business_microeconomics/MICROECON_TRACK_PORTFOLIO.tex \
	07_mathematics_quotient_manifold_bridges/MATH_QUOTIENT_MANIFOLD_BRIDGES_SUBTHESIS.tex

.PHONY: help verify verify-checksums verify-manifest verify-csv verify-tex verify-macro verify-taste verify-bio verify-dicke verify-contact verify-species-prior verify-instruments verify-earth verify-umlaut pdfs clean

help:
	@printf "Targets:\n"
	@printf "  make verify            Run all offline integrity and schema checks\n"
	@printf "  make verify-checksums  Verify provenance/SHA256SUMS.txt (sha256sum -c)\n"
	@printf "  make verify-manifest   Validate provenance/VERIFIED_RECEIPTS_MANIFEST.json\n"
	@printf "  make verify-csv        Validate 01_anthropology_linguistics/folklore_atlas_table.csv\n"
	@printf "  make verify-tex        Check UTF-8 encoding and document markers for all 7 .tex files\n"
	@printf "  make pdfs              Compile the 7 LaTeX portfolios into $(BUILD_DIR)/\n"
	@printf "  make clean             Remove temporary $(BUILD_DIR)/ output\n"

verify: verify-checksums verify-manifest verify-csv verify-tex verify-macro verify-taste verify-bio verify-dicke verify-contact verify-species-prior verify-instruments verify-earth verify-umlaut
	@printf "ALL OFFLINE VERIFICATION CHECKS PASSED\n"

verify-checksums:
	sha256sum -c --quiet provenance/SHA256SUMS.txt
	@printf "OK: provenance/SHA256SUMS.txt (%s files verified)\n" "$$(wc -l < provenance/SHA256SUMS.txt)"

verify-manifest:
	@$(PYTHON) -B -c 'import json; d = json.load(open("provenance/VERIFIED_RECEIPTS_MANIFEST.json", encoding="utf-8")); assert d.get("schema_version") == "unlv_masters_thesis_provenance/v1"; assert d.get("certifies_zero_unknowns") is False; studies = d.get("public_verified_studies", []); assert len(studies) == 27; assert all({"study_id", "status", "artifact_sha256"} <= set(s) for s in studies); assert len(d.get("sealed_blind_studies_zero_bits_exposed", [])) == 3; assert len(d.get("pinned_public_corpora", {})) == 3; print(f"OK: VERIFIED_RECEIPTS_MANIFEST.json ({len(studies)} public studies, 3 sealed blind suites, 3 pinned corpora)")'

verify-csv:
	@$(PYTHON) -B -c 'import csv; rows = list(csv.DictReader(open("01_anthropology_linguistics/folklore_atlas_table.csv", newline="", encoding="utf-8"))); assert len(rows) == 12; req = {"id", "title", "domain", "discreteness_kappa", "geometry_regime"}; assert all(req <= set(r) and r["id"] for r in rows); print(f"OK: folklore_atlas_table.csv ({len(rows)} rows)")'

verify-tex:
	@$(PYTHON) -B -c 'import sys; srcs = sys.argv[1:]; [None if (open(p, encoding="utf-8").read().count("\\begin{document}") == 1 and open(p, encoding="utf-8").read().count("\\end{document}") == 1) else (_ for _ in ()).throw(AssertionError(p)) for p in srcs]; print(f"OK: {len(srcs)} LaTeX source files checked")' $(TEX_SOURCES)

verify-macro:
	@$(PYTHON) -B 08_macroeconomics_monetary_efficiency/experiments/run_macro_tinbergen_gpu_audit.py >/dev/null
	@printf "OK: Track 08 macro Tinbergen/S-1/SWF/15-chair/Monetary-Diphthong audit passed (M-T1..M-T5)\n"

verify-taste:
	@$(PYTHON) -B 02_machine_learning/sheaf_research_taste_identifiability/experiments/verify_research_taste_identifiability.py >/dev/null
	@printf "OK: Track 02 Research Taste Identifiability Sheaf passed (RT-T1..RT-T6)\n"

verify-bio:
	@$(PYTHON) -B 01_anthropology_linguistics/sheaf_bio_diphthong_local_chart/experiments/verify_bio_diphthongs.py >/dev/null
	@printf "OK: Track 01 Biological Diphthong & Local-Chart Sheaf passed (ANT-T1..T6, WHALE-T1..T3)\n"

verify-dicke:
	@$(PYTHON) -B 07_mathematics_quotient_manifold_bridges/sheaf_dicke_folded_ipi_denoiser/experiments/verify_dicke_sheaf.py >/dev/null
	@printf "OK: Track 07 Dicke Lock-In + Folded-IPI + Blind 3D Ocean Subspace Sheaf passed (DFI-T1..T6)\n"

verify-contact:
	@$(PYTHON) -B 01_anthropology_linguistics/sheaf_contact_seams_vs_1bit_universal/experiments/verify_contact_sheaf.py >/dev/null
	@printf "OK: Track 01 Contact Seams vs 1-Bit Universal & 3+5=8 Sign Union Sheaf passed (CS-T1..T6)\n"

verify-species-prior:
	@$(PYTHON) -B 01_anthropology_linguistics/sheaf_sparse_species_prior_charts/experiments/verify_species_prior_sheaf.py >/dev/null
	@printf "OK: Track 01 Sparse Evolutionary Priors vs Local Charts Sheaf passed (MVP-T1..T5, 3,181 real mammal calls)\n"

verify-instruments:
	@$(PYTHON) -B 01_anthropology_linguistics/sheaf_acoustic_instrument_atlas/experiments/verify_instrument_atlas_sheaf.py >/dev/null
	@printf "OK: Track 01B 6-Category x 30-Instrument PhD Acoustic Atlas Sheaf passed (all 6 families + CARE/AIATSIS/ICIP)\n"

verify-earth:
	@$(PYTHON) -B 01_anthropology_linguistics/sheaf_music_of_earth_bioacoustic_atlas/experiments/verify_music_of_earth_sheaf.py >/dev/null
	@printf "OK: Track 01 Music & Light of Earth Bioacoustic/Biophotonic Sheaf passed (MOE-T1..T5, 8 real WAVs)\n"

verify-umlaut:
	@$(PYTHON) -B 01_anthropology_linguistics/sheaf_umlaut_anticipatory_folding/experiments/verify_umlaut_folding_sheaf.py >/dev/null
	@printf "OK: Track 01A Germanic i-Umlaut Anticipatory Folding & Zero-Mul RTL Sheaf passed (UM-T1..UM-T6, 512/512 Icarus+Yosys)\n"

pdfs:
	@command -v $(TEX) >/dev/null 2>&1 || { printf "ERROR: %s not found. Install TeX Live >= 2023 (texlive-xetex, texlive-latex-recommended, texlive-latex-extra, texlive-science, texlive-publishers) or pass TEX=pdflatex.\n" "$(TEX)" >&2; exit 1; }
	@mkdir -p $(BUILD_DIR)
	@for src in $(TEX_SOURCES); do \
		printf "Compiling %s -> %s/\n" "$$src" "$(BUILD_DIR)"; \
		$(TEX) -interaction=nonstopmode -halt-on-error -output-directory=$(BUILD_DIR) "$$src" >/dev/null; \
		$(TEX) -interaction=nonstopmode -halt-on-error -output-directory=$(BUILD_DIR) "$$src" >/dev/null; \
	done
	@printf "OK: compiled %d PDFs in %s/\n" "$$(echo $(TEX_SOURCES) | wc -w)" "$(BUILD_DIR)"

clean:
	rm -rf $(BUILD_DIR)
