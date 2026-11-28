# New Expansion Rate Anomalies at Characteristic Redshifts Geometrically Determined using DESI-DR2 BAO and DES-SN5YR Observations

[2505.19083v2](https://arxiv.org/abs/2505.19083v2) · Review 0.1.0-rc2

**Partly reproduced.** The printed tension arithmetic is compatible with rounding in all 105 rows. Eight expansion-rate uncertainties disagree with the displayed propagation formula.

**Limit:** The eight rows exclude the headline case. Both primary reconstructions fail a control and use different estimators. The reported 4–5σ remains unresolved.

## Checked scope

- The printed tension arithmetic is compatible with rounding in all 105 rows. Eight expansion-rate uncertainties disagree with the displayed propagation formula.

Not checked: The eight rows exclude the headline case. Both primary reconstructions fail a noiseless control and use a different estimator. The reported 4–5σ significance remains unresolved.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| C2: Planck 2018 predictions — 105 of 105 D\_A and 103 of 105 E values reproduce in A and B; the two z7 exceptions fall within tolerance once radiation is included | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [EXTRACTS.json](EXTRACTS.json) |
| C3: Tension tables; ms.tex l. 535 and 586 — Both tension columns pass their rounding tests in all 105 rows; eight σ\_E entries are incompatible with the displayed formula, e.g. the shifted-supernova sixth root prints 0.049 against the formula range \[0.06330047, 0.06687739\] (S1) | independent\_implementation | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md), [EXTRACTS.json](EXTRACTS.json) |
| C4: ms.tex l. 439–441, 4–5σ at z1–z3 — Not reproduced by either fixed-knot reconstruction (A 0.13/0.78/1.05, B 0.078/0.847/1.029 against 4.52/4.77/4.34), but both fail control K2 and neither implements the authors' estimator | independent\_implementation | unresolved / inconclusive | [EVIDENCE.md](EVIDENCE.md), [EXTRACTS.json](EXTRACTS.json) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Prepared with AI assistance. Implementation A (Claude) and implementation B (Codex, in a separate conversation without A's results) were reviewed by a separate Codex critic. This candidate assembles saved evidence; no scientific code was run for it.

Tools: Claude Code with claude-opus-5-5, reasoning effort high (A); Codex Desktop 0.171.0-alpha.13 with gpt-6.2-astra, reasoning effort high (B and critic); Python. Human involvement: The owner approved the scientific status and route on 25 November 2026. The decision of 25 November covered scientific scope and routing..
