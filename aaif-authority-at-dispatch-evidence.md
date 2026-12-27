# OpenLine — authority at dispatch, effect closure, and provider replacement

**Terrynce White · December 26, 2026 · Public implementation-evidence crosswalk**

OpenLine separates a principal's current authority, the receiver's decision to execute, and evidence that a protected effect actually occurred. A real Claude-to-Codex replacement experiment recorded two permitted local effects and a refusal of revoked authority, while preserving the principal's authority history. The implementation and its evidence are publicly inspectable.

This note supplies a dated, source-pinned comparison record for the questions raised in the AAIF Identity & Trust Working Group's [authority-at-dispatch comparison #13](https://github.com/aaif/wg-identity-and-trust/issues/13) and [delegated-authority cases #22](https://github.com/aaif/wg-identity-and-trust/issues/22). It is supplemental author-operated evidence, **not** an AAIF test result, a request to alter a frozen testing round, an independent conformance assessment, or a claim of superiority. It uses distinct historical experiments rather than presenting them as one qualified integrated deployment.

## The comparison's unresolved evidence boundary

The [December 18 AAIF Round 2 execution report](https://github.com/aaif/wg-identity-and-trust/issues/13#issuecomment-7826579355), updated December 19, reports 11 case records. In its observed-effect field, eight are not applicable, two report no effect (pre-dispatch refusals), and one is unknown. None records a positively observed completed downstream effect. This is a fact about that published matrix, not a claim that MintID, Proofable or Radiolaria cannot execute or verify effects elsewhere. MintID's multi-node revocation measurements and the other implementations' verified records remain substantial evidence for the properties they actually test.

OpenLine's public September experiments address that boundary directly. PLATFORM-EXIT-LIVE-001 shows positive local effects both before and after a provider replacement, plus an observed refusal in between. PROVIDER-EFFECT-LIVE-001 shows one externally observable GitHub mutation despite unresolved signed closure. This is additional evidence of a different obligation, not a matched speed or safety ranking over the Round 2 participants.

The distinction has a necessary verification consequence. A receiver-side admission or refusal is evidence about authority; a terminal target-state observation is evidence about consequence. In the presence of a lost acknowledgement, neither admission alone nor absence of a closure record determines the effect count. A comparative claim about consequences therefore requires evidence distinguishing those possibilities, or an explicit unknown. This is the question raised in [OpenLine's September 16 Proof-of-Control submission](https://github.com/LFDT-ProofOfControl/ov-poc-standard/issues/57) and the [authored provider-replacement use case](https://github.com/LFDT-ProofOfControl/ov-poc-standard/pull/84), incorporated through PR #96.

A next comparison should require positive-effect controls and measure effect readback, idempotency, stale authorization and closure uncertainty on the same protected operation. Round 2's published schedule reserves final closing for January 8, 2027; this supplemental record does not request alteration of its frozen execution environment or scorecard.

## Implementation and inspected evidence

| Artifact | Pinned source | Scope |
|---|---|---|
| OpenLine Wallet | [44c0a75fd4f0b74a23bdd45eb3fd28d3b237acba](https://github.com/terryncew/openline-wallet/tree/44c0a75fd4f0b74a23bdd45eb3fd28d3b237acba) | Principal-controlled signed authority history, receiver decision, local effects |
| Agent Authority Conformance Benchmark (AACB v0.3.0) | [f822e059b3f1311aa541aeff57e9099c02a3683c](https://github.com/terryncew/agent-authority-conformance-benchmark/tree/f822e059b3f1311aa541aeff57e9099c02a3683c) | Portable local lifecycle test; historical self-conformance result |
| OpenLine Connect | [54159c6735f53b1fe9137f092c5152e05befe481](https://github.com/terryncew/openline-connect/tree/54159c6735f53b1fe9137f092c5152e05befe481) | Local transactional receiver, idempotency, offline receipt verification |

These are public source snapshots. The individual reports retain their original execution commits.

## Comparison with the proposed delegated-authority cases

| AAIF case | Existing observable evidence | Residual / status |
|---|---|---|
| 1. Revocation cascades | Wallet demonstrates refusal of an explicitly revoked mandate. | Multi-hop cascade across independently operated trust domains: not demonstrated. |
| 2. Wrong action/target, replay, quantitative constraints | Connect demonstrates an exact-action local grant, one local record effect, replay and verification. AACB's historical Wallet self-run failed S15 (single-use replay); see raw record below. | Different implementations; Connect does not retroactively fix the Wallet run. Cross-domain cumulative allowance and external idempotency not established. |
| 3. Stale status and expiry | Historical AACB Wallet self-run refused revoked G1 before and after restart; Wallet public reference uses signed updated bundles, receiver-held standing and bounded bundle age. | No measured external propagation bound from these tests. Separately test unavailable status and stale-but-signed rollback. |
| 3a. Status rollback following V2 | Public Wallet design records previously accepted standing. The AACB restart test establishes persistence for its tested case. | Not an execution of the proposed fixed-grant V2–V1–restart test; cannot infer unseen revocation freshness from a high-water mark. |
| 4. Escalation authority unavailable | No exact matching AAIF case in these artifacts. | Untested here. |
| 5. Authority amplification across hops | No claimed cross-domain multi-hop implementation test. | Untested here. |
| 6. Identity remains valid after authority ceases | Platform exit demonstrates old mandate refused after revocation; same principal issues separately authorized successor mandate. | Exact identity-valid/grant-expired AAIF case not separately run in this mapping. |
| 7. Delegation privacy | No claimed test satisfying the proposed privacy predicates. | Untested here. |
| 8. Wrongful/disputed revocation | Historical records remain attributable after revocation; provider-switch test preserves authority history. | No tested general contest, reversal, or restoration of downstream delegation. |

Neither the December comparison nor its proposed appendix has been run end-to-end against OpenLine. No unsupported case is counted as a pass.

## Observable execution records

### Provider replacement — PLATFORM-EXIT-LIVE-001 (September 4)

[Report](https://github.com/terryncew/openline-wallet/blob/44c0a75fd4f0b74a23bdd45eb3fd28d3b237acba/PLATFORM_EXIT_LIVE_001.md) · [frozen evidence](https://github.com/terryncew/openline-wallet/tree/711ced888befc6ed9f64dd22cc30e9a14f7b5cb1/proofs/platform-exit-live-001) · [Actions run 33841050124](https://github.com/terryncew/openline-wallet/actions/runs/33841050124)

| Event | Receiver decision | Consequence |
|---|---|---|
| Claude before revocation | ALLOWED | Local staging effect |
| Claude after revocation | STOPPED / MANDATE_REVOKED | No new effect |
| Codex with successor mandate | ALLOWED | Local staging effect |

Two effects, three receipts. Run commit `711ced888befc6ed9f64dd22cc30e9a14f7b5cb1`; archived artifact SHA-256 `281ae549b31f7a9f4ec940395da488d2b6fa5eb12a9c9bb70471dcc314532203`.

Both AI hosts were real; the receiver continuously ran on localhost with intentionally safe staging effects. No production credential transfer, hostile process isolation or independent cross-machine operator is established.

### Lost effect closure — PROVIDER-EFFECT-LIVE-001

[Report and repair boundary](https://github.com/terryncew/openline-wallet/blob/44c0a75fd4f0b74a23bdd45eb3fd28d3b237acba/PROVIDER_EFFECT_LIVE_001.md) · [Actions run 34163238256](https://github.com/terryncew/openline-wallet/actions/runs/34163238256)

One real disposable GitHub merge was observed (merge SHA `826dccd653f35743f4b0e25a02ed3c6c8ed321e0`). In the held-acknowledgement arm, revocation occurred before receipt closure; the subsequent status read returned a null merge SHA. Although the effect was independently observable through public GitHub reads, the original signed result remains INCONCLUSIVE; no signed Arm B effect receipt or closure certificate exists. A bounded read-only reconciliation repair passed local tests, but a repaired full live closure is not documented in this pinned report.

Decisions, effects and closure must remain distinct. Silence or a lost response cannot convert a completed effect to “no effect”; equally, a signed decision alone cannot establish an external effect.

### Revocation timing — AUTHORITY-IN-TIME-001

[Controlled experiment](https://github.com/terryncew/openline-wallet/blob/44c0a75fd4f0b74a23bdd45eb3fd28d3b237acba/AUTHORITY_IN_TIME_001.md) distinguishes prevention from late revocation. It admits a protection claim only when the supported detection, propagation, receiver, stop and uncertainty budget is strictly less than the consequence horizon. No worst-case transport or cross-machine cancellation bound is asserted.

### Historical self-conformance — AACB v0.3.0

[Frozen contract](https://github.com/terryncew/agent-authority-conformance-benchmark/blob/f822e059b3f1311aa541aeff57e9099c02a3683c/FREEZE.md) · [raw step records](https://github.com/terryncew/agent-authority-conformance-benchmark/blob/f822e059b3f1311aa541aeff57e9099c02a3683c/evidence/openline-self/steps.jsonl) · [summary](https://github.com/terryncew/agent-authority-conformance-benchmark/blob/f822e059b3f1311aa541aeff57e9099c02a3683c/evidence/openline-self/summary.json)

Frozen September 29 at 19:09:13 UTC. Historical September 30 Pacific self-run: ALLOW 4/4, DENY 2/4, **NOT CONFORMANT**. Revocation before/after restart passed; S10 stale-owner supersession and S15 single-use replay failed, each producing an extra effect. Both failures remain in the public raw rows. No current Wallet rerun is claimed.

For the benchmark's two conformant reference drivers and seven faulty controls, the public reproduction script can be run in a disposable checkout:

```sh
git clone https://github.com/terryncew/agent-authority-conformance-benchmark.git
cd agent-authority-conformance-benchmark
git checkout f822e059b3f1311aa541aeff57e9099c02a3683c
bash reproduce.sh
```

The script reproduces the nine reference/fault-driver cases; it does not rerun the separate historical Wallet self-test. The observer checks decisions, reasons and effect deltas, not merely verdict strings.

## Prior standards record

The effect-closure distinction is also a previously submitted LF Decentralized Trust Proof-of-Control use case: [issue #57](https://github.com/LFDT-ProofOfControl/ov-poc-standard/issues/57), [PR #84](https://github.com/LFDT-ProofOfControl/ov-poc-standard/pull/84), merged via [PR #96](https://github.com/LFDT-ProofOfControl/ov-poc-standard/pull/96) with authorship retained according to the [maintainer's confirmation](https://github.com/LFDT-ProofOfControl/ov-poc-standard/pull/84#issuecomment-6049784274). That records a contribution, not adoption or certification.

## A discriminating comparison

For a future independently operated comparison, use the same fixed grant and effect identifier across implementations. Record (a) the authenticated current authorization version and status evidence used at the receiver, (b) dispatch decision, (c) authoritative effect count, and (d) closure or explicitly unresolved status. Repeat after revocation, stale-status rollback and receiver restart. Include an authorized control so denying everything cannot pass. Preserve genuine gaps, including any unobserved effect, and record timing separately from correctness.

Any evaluation of this work should cite the exact source pin, case, input, expected outcome, observable output and residual uncertainty. Counterexamples or competing implementations are welcome under the same criteria. No classification here constitutes conformance to an unratified comparison appendix.


---

## Dated qualification supplement — December 26, 2026 (later portfolio review)

The original note above and the [version cited in the AAIF discussion](https://github.com/terryncew/openline-technical-notes/blob/b6c3bc5a3aa1e1abf1dcc541a3b91eb657f164c4/aaif-authority-at-dispatch-evidence.md) are preserved. This supplement identifies additional already-public evidence and tooling for the proposed minimum observation requirements. It is a source-pinned documentary comparison, not a fresh execution or standards certification.

**An implementation-independent evaluator already exists.** OpenLine Bureau's published conformance kit accepts a minimal receipt emitted by any receiver, without requiring OpenLine internals. Its [claim taxonomy](https://github.com/terryncew/openline-bureau/blob/378aa99687cf98018f6042a715a0e19a19ad097c/conformance/claims.md) distinguishes current authority, dispatch decision, observed effect and post-revocation enforcement. A denial without effect evidence supports a decision claim only. The kit distinguishes an assertion that an effect was absent from independently verified absence. A successful validation is structural evidence, not authentication or a new observation of the effect.

The [pinned public evidence collection](https://github.com/terryncew/openline-bureau/blob/378aa99687cf98018f6042a715a0e19a19ad097c/PUBLIC_EVIDENCE.md) reports validation of seven frozen experiment bundles and 42 derived receipts, preserving terminal classifications and original source bytes. Unknown and failed results remain visible. The bundled unsigned projections do not establish authenticity. The [reader and reference receiver](https://github.com/terryncew/openline-bureau/blob/378aa99687cf98018f6042a715a0e19a19ad097c/conformance/README.md) can be exercised against the pinned source with Python's standard library:

```sh
git clone https://github.com/terryncew/openline-bureau.git
cd openline-bureau
git checkout 378aa99687cf98018f6042a715a0e19a19ad097c
python3 -m bureau.evidence public-evidence
python3 -m bureau.validate conformance/examples/05-partial-receipt.json --claim REVOCATION_ENFORCEMENT_OBSERVED
python3 -m bureau.conformance conformance/examples/
```

The partial-receipt step intentionally asks for an unsupported claim; a nonzero status is the correct refusal, not a failed installation. These commands concern the published conformance layer, not a new independently operated external resource.

**Receiver-boundary verification has a portable challenge.** The [frozen consequence-gate contract](https://github.com/terryncew/openline-kill-switch/blob/a303796745164e3c186d7a45cc090004afdc8e7f/portable/README.md) was exercised in two materially separate reference implementations (lock-guarded file store and SQLite), with the same seven covered path outcomes. Two especially discriminating cases are a stale receiver that locally admits an action after STOP and work admitted before STOP that attempts to finalize afterward. Both are refused at the final effect boundary in the reference experiment. The original [claim record](https://github.com/terryncew/openline-kill-switch/blob/a303796745164e3c186d7a45cc090004afdc8e7f/CLAIM.md) reports 20 bounded STOP-versus-finalize trials and no forbidden orderings, at a local trusted shared serialization boundary. This is portability across two separately implemented mechanisms, not proof of global cancellation or independent organizational validation.

**Later receiver qualification makes the boundary more concrete.** November's [Living Projects release record](https://github.com/terryncew/openline-living-projects/blob/e3234b643040a80916fbc47a1240f38641da916c/RELEASE_NOTES.md) documents 203 passing and three skipped bundled tests, plus 27/27 separate adversarial checks against the repaired tree. Those checks include malformed signed caps, valid local effects and zero effect-row increase on refusal. Two scripted disruptions, revocation, replacement and preservation of unrelated work were exercised. The conventional comparison achieved parity on the scored admission/refusal/retry/revocation outcomes. This is broader local receiver qualification, not a new live provider or independent resource experiment.

**A bypass control is essential.** The [public Receipt Gate Fire Drill](https://github.com/terryncew/openline-receipt-gate/blob/cfc805faa1e8b79f0711809e079aa2d5d71b8bd1/README.md) reports that OpenLine and a competent JWT-based comparator both refused four out of four protected attempts after revocation and both allowed a direct unguarded SQLite write. This is evidence for testing the actual effect boundary, not evidence that one authorization format is inherently superior.

Together these records supply an implementation-neutral claim vocabulary, adversarial challenge and verified historical evidence that a comparison may reuse. They support the methodological contribution: an authority decision and an external consequence are different claims, and a final receiver gate must cover the path to the effect. None of these local or documentary qualifications supersedes the actual GitHub mutation described above, upgrades its unresolved signed closure to a pass, or establishes matched overall superiority. The next independent comparison should apply the same protected-operation, positive-effect, stale-authority, replay, lost-acknowledgement and bypass obligations to all participating implementations.
