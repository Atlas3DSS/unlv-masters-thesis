// =============================================================================
// flea_umlaut_fold_op.v — Zero-Multiplier 1-Cycle Anticipatory Subspace Folding
// & Suffix-Peel Opcode (OP_UMLAUT_FOLD / OP_UMLAUT_PEEL / OP_UMLAUT_READ)
//
// Models Germanic i-Umlaut phonologization as a fail-closed hardware opcode:
//   - Given a 4-bit stem vowel/manifold address (stem_code[3:0]), a 1-bit
//     saturation/frontness flag (stem_saturated: 1 = already-front / capacity-full
//     like German /e, i/, 0 = foldable back vowel / open orthogonal fiber like
//     /a, o, u, au/), and a 2-bit downstream boundary/lens tag (suffix_tag[1:0]):
//   - OP_UMLAUT_FOLD: if suffix_tag != 0 and !stem_saturated, folds suffix_tag
//     into the orthogonal fractionalized fiber (fiber_bits) WITHOUT mutating
//     stem_code (0 bleed on S_flat), sets suffix_peeled=1 (0 trailing suffix
//     bytes!), and outputs status=10 (FOLDED_PEELED).
//   - SATURATION / MERGER GUARD (Belnap 1,1 fail-closed): if suffix_tag != 0
//     and stem_saturated == 1, REFUSES to peel (suffix_peeled=0, keep_suffix=1,
//     status=11 SATURATED_KEEP_SUFFIX) — preventing catastrophic homophonic
//     merger (e.g. Stein/Steine cannot drop -e).
//   - Toggle-OFF = 0 exact bypass (toggle_enable=0 -> stem passed untouched,
//     fiber=0, peel=0, keep_suffix=(suffix_tag!=0), status=00).
//
// State: 0 flip-flops (pure 1-cycle combinational), 0 multipliers.
// License: Apache-2.0
// =============================================================================
`timescale 1ns/1ps

module flea_umlaut_fold_op (
    input  wire       toggle_enable,   // 0 -> exact Toggle-OFF=0 bypass
    input  wire [3:0] stem_code,       // S_flat base identity (preserved 0-bleed)
    input  wire       stem_saturated,  // 1 -> already-front / C>=k full fiber
    input  wire [1:0] suffix_tag,      // 00=none, 01/10/11=boundary/lens/plural bit
    input  wire       vl_ledger_known, // 1 -> external VL holds peeled rule provenance
    output wire [3:0] out_stem,        // Exact stem identity (always == stem_code!)
    output wire [1:0] out_fiber,       // Orthogonal fractionalized diphthong fiber
    output wire       suffix_peeled,   // 1 -> trailing suffix peeled to 0 bytes
    output wire       keep_suffix,     // 1 -> explicit trailing suffix MUST be kept
    output wire       opacity_alarm,   // 1 -> peeled without VL provenance (Kiparsky opacity)
    output wire [1:0] op_status        // 00:BYPASS/NO_SUFFIX, 01:OPAQUE_PEEL_WARN, 10:FOLDED_PEELED, 11:SATURATED_MERGER_GUARD
);
    wire has_suffix = (suffix_tag != 2'b00);
    wire can_fold   = toggle_enable & has_suffix & (~stem_saturated);
    wire sat_block  = toggle_enable & has_suffix & stem_saturated;

    // S_flat stem identity is NEVER mutated (0.0 bleed invariant!)
    assign out_stem      = stem_code;
    assign out_fiber     = can_fold ? suffix_tag : 2'b00;
    assign suffix_peeled = can_fold;
    assign keep_suffix   = has_suffix & (~can_fold);
    assign opacity_alarm = can_fold & (~vl_ledger_known);

    assign op_status = (!toggle_enable || !has_suffix) ? 2'b00 :
                       sat_block                       ? 2'b11 :
                       (!vl_ledger_known)              ? 2'b01 :
                                                         2'b10;
endmodule
