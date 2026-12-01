# The sharp price of worst-question adaptivity in monotone probability recalibration

Research note v0.1, December 1, 2026. Jingkun Zhang (Independent Researcher, ORCID 0009-0002-5055-2527).

We resolve the order question of Li and Yang (2026), Section 6.2 problem 8, in their original fixed-effects monotone recalibration model with independent observations and a common non-atomic design law. The optimal worst-question adaptive competitive ratio is of order 1+min(n,log_+(m^2/n)). A single exceptional question proves the lower bound for unrestricted joint-data procedures, and an asymmetric-prior progressive mixture of pooled and oracle-tuned estimators achieves the matching order. No exact leading constant, simultaneous confidence bound, empirical climate-data validation or certified global priority is claimed.

Problem source: X. Li and C. Yang, *Recalibrating Many Questions with Few Labels: Minimax Rates and Identification Limits*, [arXiv:2610.18488](https://arxiv.org/abs/2610.18488), Section 6.2 problem 8. We credit their per-question lower bound, pooled and oracle estimator bounds, and the established constrained-risk and exponential-weights methods.

- main.pdf and main.tex: analytical proof and source.
- verify.py: standard-library Python 3 corroborative checks; run `python verify.py`.
- CHECKS.txt, PRIOR_ART.md: validation and scope.
- SHA256SUMS: payload hashes, excluding itself and the ZIP.

The theorem is about max of expected excess Brier risks; it does not assert a simultaneous or calibration-error-only guarantee. The finite checks are not the universal proof. No external peer review. ChatGPT assisted with the proof, checks and manuscript; AI systems are not scholarly authors. Original scholarly text CC BY 4.0, original code MIT, to the extent of rights held.

## Published archive (2026-12-01)

- Version DOI: [10.5281/zenodo.24723774](https://doi.org/10.5281/zenodo.24723774)
- Concept DOI: 10.5281/zenodo.24723773
- [GitHub v0.1](https://github.com/kiritozjk/worst-question-recalibration-adaptivity/releases/tag/v0.1), immutable commit `4eff8f275258df5855a980b8a7416341b9ec6939`.
- Actual Zenodo ZIP: 162787 bytes; MD5 `a3ca7ec0b45e52415713ac62e31219e1`; SHA256 `4716ca445a8ef53515371223d76ffab906e57bacb48f1bf11f204ad245db467b`; 12/12 exact tagged blob matches. No missing, extra or changed files.
- Post-release DOI entry only; tagged README and SHA256SUMS unchanged.
