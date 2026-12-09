# Locked Changed-Input Record — completed run

Prediction: [unchanged student prediction](https://github.com/owentsay-code/Ticker-Research/blob/a90adb838141824fdb2eff01b6986a0e50afa44f/Capstone_Integrated_Finance/docs/locked-prediction.md). Commit `a90adb838141824fdb2eff01b6986a0e50afa44f` was pushed to GitHub before the run. The public raw file was fetched without credentials and compared byte-for-byte with the local prediction. Student authorship declaration is in `locked-authorship-attestation.md`; this is a declaration, not independent proof.

Remote bytes verified at 2026-12-01T18:57:22.009874+00:00. Run completed at 2026-12-01T18:57:22.067004+00:00.

Command: `.venv/bin/python run_locked.py --verified-prediction /private/tmp/verified-capstone-prediction.md`. The temporary argument was the downloaded immutable prediction; it can be downloaded again from the linked commit. `run_locked.py` refuses to overwrite an existing result.

Changed input: WACC 10% → 12%. Fixed inputs: growth haircut 0 pp, transmission 50%, loss budget 4%, costs 25 bps, reserve proxy enabled, terminal growth 3.5%, frozen prices and all other corporate assumptions.

| Output | Before | After |
|---|---:|---:|
| Corporate value/share | $209.275411 | $158.257700 |
| Decline relative to base | 0% | 24.378264% |
| Effective ACWI cap | 40.000000% | 32.816119% |
| Feasible grid portfolios | 14 | 0 |
| Research candidate | 40% SGOV / 20% VGIT / 0% VCIT / 40% ACWI | None |
| Action | DEFER implementation; 0% delegated | Unchanged |
| System | REVISE before decision use | Unchanged |

## Prediction comparison and diagnosis

The predicted 20–30% value decline was supported: actual decline was 24.378264%. The predicted tightening and possible infeasibility occurred: equity cap fell to 32.816119% and the feasible set became empty. A cap above zero can still imply infeasibility because the return floor, fund caps and other constraints operate together on the 5-point grid. The corporate constraint is based on scenario loss, not a margin-of-safety or coverage-ratio rule.

The unchanged non-approval direction was supported, but the prediction's labels were incorrect: the capstone baseline was DEFER action / REVISE system, not two REJECT verdicts. The inherited Project 2 did recommend rejection of live allocation, which is a plausible source of confusion, but this diagnosis is an inference. The original words remain untouched.

The prediction also assumed terminal growth around 2–3%; the model uses 3.5%. The experiment establishes sensitivity to this one WACC change; it does not prove WACC is the most sensitive input across all plausible ranges or that a higher WACC hurts every aspect of the investment case. The action/system recommendations are governed by unresolved policy and evidence gaps, so they do not automatically change with the numeric portfolio result.

Machine evidence: `outputs/locked-result.json` includes exact inputs, outputs, data hash, code hashes and timestamps. This locked experiment is distinct from the already-run growth contradiction test and the Purdue AI-proposed scenario.
