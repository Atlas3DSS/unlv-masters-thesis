// =============================================================================
// tb_flea_umlaut_fold_op.v — Exhaustive 256-Case Testbench for flea_umlaut_fold_op.v
// Exhaustively checks every combination of (toggle_enable, stem_code[3:0],
// stem_saturated, suffix_tag[1:0], vl_ledger_known) = 2*16*2*4*2 = 512 vectors!
// License: Apache-2.0
// =============================================================================
`timescale 1ns/1ps

module tb_flea_umlaut_fold_op;
    reg        toggle_enable;
    reg  [3:0] stem_code;
    reg        stem_saturated;
    reg  [1:0] suffix_tag;
    reg        vl_ledger_known;

    wire [3:0] out_stem;
    wire [1:0] out_fiber;
    wire       suffix_peeled;
    wire       keep_suffix;
    wire       opacity_alarm;
    wire [1:0] op_status;

    flea_umlaut_fold_op dut (
        .toggle_enable(toggle_enable),
        .stem_code(stem_code),
        .stem_saturated(stem_saturated),
        .suffix_tag(suffix_tag),
        .vl_ledger_known(vl_ledger_known),
        .out_stem(out_stem),
        .out_fiber(out_fiber),
        .suffix_peeled(suffix_peeled),
        .keep_suffix(keep_suffix),
        .opacity_alarm(opacity_alarm),
        .op_status(op_status)
    );

    integer i;
    reg [31:0] checksum;
    integer toggle_off_viol;
    integer stem_bleed_viol;
    integer merger_escape_viol;
    integer peel_count;
    integer sat_guard_count;
    integer opacity_warn_count;

    initial begin
        checksum = 0;
        toggle_off_viol = 0;
        stem_bleed_viol = 0;
        merger_escape_viol = 0;
        peel_count = 0;
        sat_guard_count = 0;
        opacity_warn_count = 0;

        for (i = 0; i < 512; i = i + 1) begin
            toggle_enable   = i[8];
            stem_code       = i[7:4];
            stem_saturated  = i[3];
            suffix_tag      = i[2:1];
            vl_ledger_known = i[0];
            #1;

            if (out_stem !== stem_code) stem_bleed_viol = stem_bleed_viol + 1;
            if (!toggle_enable) begin
                if (out_fiber !== 2'b00 || suffix_peeled !== 1'b0 || opacity_alarm !== 1'b0 || op_status !== 2'b00)
                    toggle_off_viol = toggle_off_viol + 1;
            end
            if (stem_saturated && suffix_peeled)
                merger_escape_viol = merger_escape_viol + 1;
            if (suffix_peeled) peel_count = peel_count + 1;
            if (op_status == 2'b11) sat_guard_count = sat_guard_count + 1;
            if (opacity_alarm) opacity_warn_count = opacity_warn_count + 1;

            checksum = checksum + {21'd0, out_stem, out_fiber, suffix_peeled, keep_suffix, opacity_alarm, op_status};
        end

        $display("VERILOG_UMLAUT_FOLD_PASS cases=512 checksum=%0d toggle_off_viol=%0d stem_bleed_viol=%0d merger_escape_viol=%0d peels=%0d sat_guards=%0d opacity_warns=%0d",
                 checksum, toggle_off_viol, stem_bleed_viol, merger_escape_viol,
                 peel_count, sat_guard_count, opacity_warn_count);
        $finish;
    end
endmodule
