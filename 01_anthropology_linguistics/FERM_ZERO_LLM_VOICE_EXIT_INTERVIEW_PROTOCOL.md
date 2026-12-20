# FERM Protocol Addendum: Deterministic Zero-LLM Voice Exit Interview

**Status:** Proposed Methodological Protocol (`2026-12-20`, Track 01 Anthropology & Linguistics)  
**Epistemic Stance:** *Zero generative LLMs inside participant exit interviews (`certifies_zero_unknowns: false`).*

---

## Plain-English Overview

- **What breaks without it:** Researcher-led exit interviews suffer from conscious or unconscious leading cues, power-asymmetry pressure, and post-hoc paraphrasing drift. Replacing a human interviewer with a generative LLM trades human bias for hallucination, sycophancy, and unverified prompt steering.
- **What this protocol does:** Uses a strictly deterministic host system (`Atlas Ears` local speech transcription + warm pre-recorded/deterministic voice playback + classical non-LLM NLP indexing, **zero generative LLMs**) delivered over low-friction wearable smart glasses (reusing the same near-real-time edge capture pattern developed for hardware QA inspection).
- **How it works:** At the close of a fieldwork period, consenting participants put on the glasses in private, hear a warm fixed non-leading voice greeting, and respond at their own pace to **four preset, no-right-or-wrong exit questions** with zero dynamic follow-up steering.

## The Four Preset Non-Leading Exit Questions

1. **"What did you learn about yourself while having an outsider in your group?"**
2. **"What did you learn about them?"**
3. **"Do you feel like this process missed anything?"**
4. **"Would you like to follow up with more information you think the researcher may have not known to ask?"**

## Why Zero-LLM Deterministic Capture Lowers Methodological & IRB Risk

| Risk Dimension | Human-Led Exit Interview | Generative-LLM Interviewer | Deterministic Mouth + Ears + Classical NLP |
|---|---|---|---|
| **Researcher leading / social-desirability bias** | High (facial cues, tonal steering, authority framing) | Medium-High (sycophantic probing) | **Eliminated in prompt delivery** (identical fixed warm voice script) |
| **Hallucination / generative paraphrase drift** | Post-hoc memory compression | High (fluent fabrications) | **Zero generative rewrite** (raw audio + `0/80` CTC-hallucination-floor `Atlas Ears` transcript + verbatim classical NLP indexing) |
| **Participant friction** | Scheduled sit-down interrogation | Screen/keyboard typing barrier | **Low friction** (wear glasses, speak naturally, decline or stop any question) |
| **Data custody & IRB auditability** | Variable | Cloud/API leakage risk | **100% local, offline, consent-gated, community-custodied**, deterministic audit trail |

## Safeguards & What This Does Not Claim

- Does **not** replace institutional IRB review, informed consent, or community data sovereignty; participants retain explicit stop, skip, and deletion rights before any transcript leaves local custody.
- Classical NLP indexing surfaces verbatim themes and abstentions (`[00]`) for human member-checking without generating synthetic interpretations.
- `certifies_zero_unknowns: false`.
