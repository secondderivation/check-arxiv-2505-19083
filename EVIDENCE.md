# Eight uncertainties outside the rounding range

Technical finding — not externally confirmed. No author response is recorded for this addendum.

[2505.19083v2](https://arxiv.org/pdf/2505.19083v2) · Equation (20), Tables I–VI and the DESI-only appendix · [Original review](https://github.com/secondderivation/check-arxiv-2505-19083/blob/5088f4fefd0f84be090c16d7afebbd91fceac9dc/REPORT.md)

Write A for dimensionless angular diameter distance. For E = 1/(Af), equation (20) combines σA/(A²f) and σz f′/(Af²) in quadrature. The seven functions in reproduce.py use each root’s own redshift. For positive z the multipliers are nonincreasing here. Opposite endpoints therefore enclose the possible errors over the full ±0.0005 rounding box. On p. 17 a shifted-supernova entry at root 6 prints 0.049, below even 0.06330. No exception uses root 2 or 5, where the subscripts are ambiguous.

Rows identify source lines and root numbers in the v2 TeX. Columns z through sE are printed inputs and results. Later columns are derived. The first scan retained 98 entries before its count check failed. A separate check added the seven appendix entries. Some inputs repeat. Overlap alone cannot prove consistency. Both derivatives are negative, so a negative correlation can reduce the error. The witnesses fit the printed bins individually. They establish neither measured correlations nor a common covariance model.

Correlations could explain individual discrepancies. The authors’ estimator is unknown. The headline row is outside this set. Our two primary fixed-knot reconstructions failed a noiseless control. A variant passed with a different estimator. The reported 4–5σ significance remains unresolved, independently of this table check.

## Offline check

Check 105 error intervals and substitute eight individual correlation examples. The replay does not fit the data. The script and derived tables, where included, are Second Derivation verification material. No paper, author software or underlying survey data are bundled.
