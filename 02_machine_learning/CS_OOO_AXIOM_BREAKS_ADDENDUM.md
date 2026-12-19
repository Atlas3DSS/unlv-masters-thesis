# Three Hardware Axioms That Break When Porting Out-of-Order Speculation to LLM Agents

**Abstract.** 2026 LLM-agent runtimes import out-of-order (OoO) CPU primitives—Tomasulo scheduling, reorder-buffer (ROB) rollback, threshold gating, and copy-on-write state—without the silicon invariants that keep hardware speculation net-positive and isolated. Pairing six kernel-verified Lean 4.18.0 proofs (zero `sorryAx`, zero custom axioms) with an explicitly labeled analytic mechanistic model and live AMD Zen 3 silicon measurements, we isolate three broken axioms: open-loop gating under low negative predictive value (PVN) and static residency (`-43.7%` IPC, energy `1.316->1.372`), zero-noise sequential commit versus noisy monotonic verification (`3.292` vs. `1.735` cyc/pair), and partial-rollback non-interference ($\mathcal{C}\subsetneq\mathcal{O}$; Zen 3 `1.94->37.01 ns` leak through `0` return, `4096/4104 B` STLI aliasing, `13.3x` STLF cliff). Live LLM-agent execution remains open (`BOTH_NOT_YET_ACHIEVED_ON_LIVE_LLM_AGENT`), bounded by three workstation falsification tests.

## 1. Motivation and Dual-Grounding Scope

Recent agent systems port superscalar speculation onto tool-using LLMs: dependency-tracked dispatch (`TomasuLLM` [1], `Speculative Actions` [2]), confidence gating (`Cost-Aware Speculative Execution` [3]), and copy-on-write KV rollback (`TransKV` [4]), borrowing from Tomasulo [5], ROB precise interrupts [6], associative issue-queue wakeup complexity [7], Store Sets [8], and pipeline gating [9, 10]. Silicon OoO assumes deterministic opcodes, exact address equality, and bounded microstate. Under our dual-grounding standard, every break cites published baselines plus both (a) Lean 4.18.0 proofs (`scripts/OooAxiomBreaks.lean`, SHA-256 `6c5ff3c89b8003b6a933d0af18bd1f797bb9f5d229adad1bbd4706fbabb4c422`; `lean4_kernel_receipt.txt`: 6 theorems, core axioms only) and (b) live AMD Ryzen 9 5900XT (Zen 3, core 0) measurements (`ooo_silicon_discriminators_zen3.json`, `ooo_silicon_gauntlet_final_zen3.json`) alongside an analytic mechanistic model (`ooo_manne_storesets_honest_v2.json`, explicitly not gem5).

## 2. Break 1: Open-Loop Gating vs. Miscalibrated PVN and Static Residency

Manne et al. [9] pipeline gating stalls fetch when low-confidence in-flight branches satisfy $N_{\text{low-conf}}\ge M$, using Grunwald et al. [10] PVN and specificity. It is an open-loop static fetch stall, not closed-loop delay-bounded control. Lean 4 `open_loop_gating_degrades_both_delay_and_energy` (witness `open_loop_gating_low_pvn_witness`) proves that whenever false-stall static energy exceeds saved wrong-path work ($n_f\Delta T P_s > n_t E_w$, $n_f\Delta T>0$), gating strictly worsens both delay and total energy. In our analytic sweep (`ooo_manne_storesets_honest_v2.json`) with static leakage, `M=1` saves energy at `PVN=0.727` (`1.624->1.369`, `p_mispred=0.12`), but at `PVN=0.11` (`0.109`, `p_mispred=0.04`) triggers `2,732` stalls, loses **`-43.7%`** IPC (`2.390->1.346`), raises total static+dynamic energy (`1.316->1.372`), and worsens EDP `1.85x`. Held GPU KV caches magnify $P_s$ during agent stalls.

## 3. Break 2: Zero-Noise Sequential Commit vs. Noisy Monotonic Verification

CPU ROBs [6] commit any non-faulting sequential op without optimizing a monotonic objective $J$ (`rob_sequential_commit_not_monotonic`). Store Sets (`SSIT`+`LFST`) [8] serialize memory timing under exact address equality ($\alpha=\beta=0$), separate from associative wakeup scaling [7]; they do not prune semantic contradictions under noisy oracles. Lean 4 `permanent_nogood_locks_out_forever` proves one false rejection permanently excludes a valid target under hard bans, whereas `decaying_nogood_recovers_in_finite_steps` guarantees recovery within $K$ ticks. In our finite `SSIT-64` sweep with hash collisions and non-aligned shift (`t=2317`), permanent hard exclusions collapse to `3.292` cyc/pair (`2,318` false serializations) vs. `1.746` optimistic; blind global resets (`128..8000`) span `1.741..3.292`; per-entry 2-bit saturating decay (Yoaz et al. [11]) wins at **`1.735`** (and `2.297` vs. `2.409..3.314` under `0.5%` noise). Agents need monotonic commit-or-keep gates and per-entry decaying predictors.

## 4. Break 3: Partial-Rollback Non-Interference

Rollback isolates execution only when committed state equals observable state ($\mathcal{C}=\mathcal{O}$). Whenever $\mathcal{C}\subsetneq\mathcal{O}$, $\text{commit}=0\not\implies I(S;\mathcal{O})=0$ (Kocher [12, 13]): physical mechanisms differ, while the partial-rollback theorem transfers (`partial_rollback_fails_noninterference`: resetting $\mathcal{C}\to c_0$ equates committed state yet leaves distinct microstate in $\mathcal{O}$). Live AMD Zen 3 probes anchor hidden microstate invariants: an early-exit 64 B compare returns identical `0` while leaking prefix length (`1.94->37.01 ns`, `k=0..48 B`); store-load stalls `+37%` at `+4096 B` (`0.646` vs. `0.472 ns` load-load) yet vanishes at `+4104 B` (`0.448 ns`, same L1D set), proving `[11:0]` partial-tag STLI aliasing; and `2x32->64` split writes cause a `13.3x` STLF cliff (`0.444->5.894 ns`). In agents, copy-on-write KV rollback leaves shared radix-cache residency, scheduler latency, and external tool effects inside $\mathcal{O}\setminus\mathcal{C}$.

## 5. Dual-Grounding Status and Real-World `PVF-T` Tests

All three breaks currently hold Lean 4 proofs plus analytic/Zen 3 anchors, but lack live speculative LLM-agent execution (**`BOTH_NOT_YET_ACHIEVED_ON_LIVE_LLM_AGENT`**). Each `PVF-T` (`<=512` chars) closes that gap on physical hardware:

|Break|Lean 4 Theorem(s)|Anchor|Live LLM Status|`PVF-T` (`<=512` chars)|
|---|---|---|---|---|
|**B1**|`open_loop_gating_degrades_both_delay_and_energy`, `..._low_pvn_witness`|Analytic `PVN=0.11`: `-43.7%` IPC, `1.316->1.372` E|`BOTH_NOT_YET_ACHIEVED_ON_LIVE_LLM_AGENT`|`PVF-T1: Run fixed M=1 gating on live vLLM/SGLang speculative tool serving at PVN<=0.15 holding KV blocks; measure NVML joules & latency vs ungated; kill B1 if both drop.`|
|**B2**|`rob_sequential_commit_not_monotonic`, `permanent_nogood_locks_out_forever`, `decaying_nogood_recovers_in_finite_steps`|`SSIT-64` `t=2317`: `1.735` (2-bit) vs `3.292` (hard), `1.741..3.292` (TTL)|`BOTH_NOT_YET_ACHIEVED_ON_LIVE_LLM_AGENT`|`PVF-T2: Run multi-agent speculative tool search with >=0.5% verifier noise and prime-step shift; compare hard bans, global TTL, and 2-bit decay; kill B2 if hard ban or one TTL wins.`|
|**B3**|`partial_rollback_fails_noninterference`|Zen 3: `1.94->37.01 ns` (`0` ret), `4096/4104 B` STLI, `13.3x` STLF|`BOTH_NOT_YET_ACHIEVED_ON_LIVE_LLM_AGENT`|`PVF-T3: Run secret-conditioned speculative prefills with CoW KV rollback on shared-radix vLLM/SGLang; probe cross-request TTFT; kill B3 if rollback alone yields I(S;O)=0.`|

## 6. Decisive 5-Line Falsification Test (Single Workstation)

1. Compile `scripts/OooAxiomBreaks.lean` (Lean 4.18.0, zero `sorryAx`) and replay Zen 3 timing/STLI/STLF probes locally.
2. Run `PVF-T1` at `PVN<=0.15`; kill Break 1 if fixed `M=1` lowers both NVML joules and latency.
3. Run `PVF-T2` under `>=0.5%` noise + prime shift; kill Break 2 if hard bans or one global TTL beat 2-bit decay.
4. Run `PVF-T3` on shared-radix KV rollback; kill Break 3 if probe TTFT yields $I(S;\mathcal{O})=0$ without partitioning.
5. Surviving all four steps proves CPU-to-agent OoO ports require closed-loop PVN control, monotonic decaying verifiers, and partitioned constant-time rollback.

## References

[1] TomasuLLM (2026), `PUBLIC_SUMMARY_OR_METADATA_ONLY`.
[2] Speculative Actions (2026), `PUBLIC_SUMMARY_OR_METADATA_ONLY`.
[3] Cost-Aware Speculative Execution (2026), `PUBLIC_SUMMARY_OR_METADATA_ONLY`.
[4] TransKV (2026), `PUBLIC_SUMMARY_OR_METADATA_ONLY`.
[5] R. M. Tomasulo, *IBM J. Res. Dev.* 1967, doi:10.1147/rd.111.0025.
[6] J. E. Smith, A. R. Pleszkun, *IEEE Trans. Comput.* 1988, doi:10.1109/12.4607.
[7] S. Palacharla et al., *ISCA* 1997, doi:10.1145/264107.264201.
[8] G. Z. Chrysos, J. S. Emer, *ISCA* 1998, doi:10.1109/isca.1998.694770.
[9] S. Manne, A. Klauser, D. Grunwald, *ISCA* 1998, doi:10.1109/isca.1998.694769.
[10] D. Grunwald, A. Klauser, S. Manne, A. Pleszkun, *ISCA* 1998.
[11] A. Yoaz et al., *ISCA* 1999.
[12] P. C. Kocher, *CRYPTO* 1996.
[13] P. Kocher et al., *IEEE S&P* 2019, doi:10.1109/sp.2019.00002.
