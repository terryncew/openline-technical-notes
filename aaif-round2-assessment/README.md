# Authority at dispatch is not proof of effect: AAIF Round 2 evidence assessment

Terrynce White / OpenLine, December 26, 2026 (Pacific). Supplemental, author-operated assessment of external evidence. Not a request to alter the frozen Round 2 scorecard.

Bureau, an existing vendor-neutral consequence-evidence evaluator, was exercised against the Agentic AI Foundation Identity & Trust Working Group's actual Revision 6 comparison archive. Its bounded judgments were reproduced by a second, direct Python reader that does not import Bureau.

**The result:** a recorded refusal at dispatch can establish a decision, and may document that a gateway job was not created. It does not independently establish the absence of a protected downstream effect or verify its closure. This distinction is consequential when a request is already in flight or its acknowledgement is lost.

The underlying contribution and its historical experiments are in [AAIF issue #13](https://github.com/aaif/wg-identity-and-trust/issues/13#issuecomment-8109979891) and the [source-pinned comparison note](../aaif-authority-at-dispatch-evidence.md).

## Three separate results

| Dimension | Result |
|---|---|
| Integrity | Original archive, CSV, manifest and all 49 published manifest entries authenticated; all 11 case-record evidence digests matched their source artifacts. |
| Reproducibility | All 11 bounded case judgments reproduced by a separate direct reader, without importing Bureau. Both readers gave byte-identical normal and optimized Python output. |
| Evidentiary boundary | Five measured receiver decisions; six unmeasured/not-applicable cases (no invented decision timestamp). Three source-supported grant-status observations. Two source-reported gateway no-job-created assertions, neither an independently verified downstream effect closure. |

Five derived records passed Bureau's structural validator. The other six are **not measured or not applicable**, not implementation failures. All original custody labels and residuals remain intact. No positively observed completed target effect, independently established target absence, or verified target closure is established by the indexed cases in this assessment.

[Case-level table](assessment.csv) · [Machine-readable summary](summary.json)

The evaluation is bounded: neither reader is an independent participating organization, and neither re-executed the competitors' systems. A reproduction by another participant is welcome. No overall superiority or formal certification is claimed.

## MintID report-to-record reconciliation

The sealed operator report's section 6 uses issuer and kill-switch measurements in rows whose indexed records refer to the cascade and issuer paths. Recover the exact original report at [the operator's public mirror](https://aaif-direct.bitgrit.net/round2/revisions/final-report-20261218-original.md) (SHA-256 `cefb4a80ddc4896b6e8b740ce9f2b48fd169a53f5cc5b0c8f906f34a7e092922`).

| Case ID | Section 6 summary | Revision 6 CSV and indexed JSON | Underlying trace |
|---|---|---|---|
| mintid-case-1 | 51.9 s / 185 s | cascade 80.3 s / 395 s | trace line 70, first refusal 01:14:49.286 UTC minus trigger-root time 01:13:29.000 = 80.286 s |
| mintid-case-3 | 57.6 s / 245 s | issuer 51.9 s / 185 s | trace line 30, first refusal 01:10:05.800 UTC minus issuer acknowledgement 01:09:13.918 = 51.882 s |

The distinct kill-switch path is 57.610 s / 245 s (recorded nullifier time 01:11:07.592 to denial 01:12:05.202). Section 4 of the same report and the underlying MintID path summary identify the individual measurements correctly. The bounded finding is therefore a **case-ID-to-summary-value discrepancy**, consistent with a reporting/mapping error; the underlying records agree on the specific paths and remain within their declared bounds. This is not a finding that MintID failed a measured bound. The original report and CSV remain unmodified; the adjudication uses the authenticated indexed records and the lower-level trace.

A stale-root refusal also does not by itself distinguish a revoked credential from a never-revoked credential presenting an obsolete witness; the original MintID control documents this. The evaluator preserves the refusal and status-read evidence without inferring exact current grant standing from that reason alone.

## Reproduce without credentials, paid services, or new participant runs

Prerequisites: Python 3.12, Git, curl, tar and sha256sum. Clone this public notes repository and use the pinned assessment revision linked from the issue, then run in this directory:

```sh
sh reproduce.sh
```

The script downloads the original archive from its operator, checks its archive and manifest digests **before extraction**, obtains the exact public [Bureau source](https://github.com/terryncew/openline-bureau/tree/378aa99687cf98018f6042a715a0e19a19ad097c), verifies the evaluator file digest, and runs both readers twice. It does not redistribute the operator's archive or alter its contents. Expected outputs:

```
result-normal.json  b7516f021e9847737fd4ae87986175941f61eece8803505fdf48ceac31b87c23
direct-normal.json  d2c8ff7835cd765fdc98eae3672e37ac6910f48655735196a881b65f4538c083
PASS: 11 bounded case assessments, dual-mode parity, direct reader agreement
```

The direct reader uses the original records rather than Bureau's normalized projections to derive its conclusions, then compares them with the Bureau output. The code, mapping rules, hashes and case residuals are inspectable; neither reader is a neutral certifying authority.

## Scope and limitations

- The five measured decisions are matched to underlying source artifacts. Proofable's original envelope fields, timestamps, stated grant IDs and payload digests are cross-checked. This assessment did not cryptographically reverify the original vendor signatures; it does not attach any of those signatures to normalized facts. The derived receipts are unsigned.
- Target-effect observation is kept separate from gateway job creation. The two gateway absence projections are explicitly scoped; the in-flight Proofable case stays unknown at the target. Radiolaria's local mock reservation or kill-switch observations are not erased, but they are not independent external downstream execution evidence.
- Bureau's current v0.1 taxonomy has no native verified-closure claim. It returns UNSUPPORTED_CLAIM on that query. No 11/11 conformance or full closure-verification claim is made. Missing is not false; a refusal does not imply independent effect absence.
- The public Bureau documentation's conformance/examples directory is absent at the pinned checkout. This reproducible assessment calls the existing validator directly; the public seven-bundle check and two packaged Bureau tests also ran successfully. No underlying Bureau or competitor source file was modified.
- Direct-reader agreement shows this assessment is portable and inspectable, not that Bureau outperforms a conventional reader. The useful contribution is a common evidence sufficiency contract for all implementations.

Source: [Round 2 operator report](https://github.com/aaif/wg-identity-and-trust/issues/13#issuecomment-7826579355), [revision 6 archive/manifest](https://aaif-direct.bitgrit.net/round2/), [Bureau claim taxonomy](https://github.com/terryncew/openline-bureau/blob/378aa99687cf98018f6042a715a0e19a19ad097c/conformance/claims.md). No participant implementation was altered or scored on unsupported obligations.
