# New Expansion Rate Anomalies at Characteristic Redshifts Geometrically Determined using DESI-DR2 BAO and DES-SN5YR Observations

[2505.19083v2](https://arxiv.org/abs/2505.19083v2) · Review 0.3.0-rc2

**Technical finding — not externally confirmed.** Equation (20) adds errors in quadrature without a covariance term. Eight of 105 reported uncertainties fall outside its rounding range.

**Limit:** Correlations could explain individual discrepancies. The authors’ estimator is unknown. The headline row is outside this set.

## Checked scope

- Equation (20), Tables I–VI and the DESI-only appendix. Check 105 error intervals and substitute eight individual correlation examples. The replay does not fit the data.

Not checked: Our two primary fixed-knot reconstructions failed a noiseless control. A variant passed with a different estimator. The reported 4–5σ significance remains unresolved, independently of this table check.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| local: Equation (20), Tables I–VI and the DESI-only appendix — Equation (20) adds errors in quadrature without a covariance term. Eight of 105 reported uncertainties fall outside its rounding range. | source\_check | held:discrepancy / pass | [reproduce.py](reproduce.py), [rows.csv](rows.csv), [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Second Derivation used Codex for an informed follow-up to the earlier review. Prior results were visible. No new blind replication or author response is claimed.

Tools: OpenAI Codex; Python 3. Human involvement: The project owner selected this issue for a separate note.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later with assertions enabled, standard library only. Check 105 error intervals and substitute eight individual correlation examples. The replay does not fit the data.
