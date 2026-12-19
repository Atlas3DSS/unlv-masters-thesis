# Provenance, Cryptographic Integrity, and Blinding Boundary

This directory records machine-readable verification receipts for every public empirical measurement cited in this repository and documents which experimental suites remain cryptographically sealed blind.

## Verification Contract

1. **Full-Repository Integrity:** Every file in this repository is listed in [`SHA256SUMS.txt`](SHA256SUMS.txt). Verify locally with:
   ```bash
   sha256sum -c provenance/SHA256SUMS.txt
   ```
2. **Public Verified Receipts:** [`VERIFIED_RECEIPTS_MANIFEST.json`](VERIFIED_RECEIPTS_MANIFEST.json) pins the exact SHA-256 digests, model/corpus hashes, sample counts, and pass/fail outcomes for every public study cited across `01_`–`06_`.
3. **Strict Blinding Separation:** Blinded confirmatory vaults (including `Exp 4/5/6` bounded-airlock runs, `7/8` `BRINE-MAPS` IR/PoliSci vaults, and the `4`-family 2.5D writing/signing real-translation vaults) are **excluded in full** (`0` evaluation bytes copied or summarized here) until formal unsealing.

## Contents

- [Verified Receipts & Blinding Boundary Manifest (`VERIFIED_RECEIPTS_MANIFEST.json`)](VERIFIED_RECEIPTS_MANIFEST.json)
- [Full Repository Checksums (`SHA256SUMS.txt`)](SHA256SUMS.txt)

<details>
<summary><strong>Limitations Statement</strong></summary>

`certifies_zero_unknowns: false`. Cryptographic SHA-256 checksums prove immutability and tamper-evidence from the time of sealing; they do not substitute for independent external replication or peer critique.

</details>
