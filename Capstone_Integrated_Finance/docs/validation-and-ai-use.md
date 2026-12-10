# Validation and AI use

Prepared December 1, 2026. This is an evidence record with explicit unfinished items, not a claim of a completed submission.

## Sources and boundary

Project 1 corporate code and Project 2 investment code are copied unchanged under `reused/`. `evidence/reuse-provenance.json` records original local paths and hashes. Public Project 2 engine was compared byte-for-byte with the local source and matched. Corporate financial values are inherited course inputs; linked SEC/issuer sources exist inside the reused model, and the December 10 verification reconciles every live opening input and share proxy to primary filings (`corporate-input-verification.md`). Forecast assumptions remain judgments. Prices end September 2026 and the inherited information date is October 22, 2026. See original mandate/data cards and `docs/methods.md`.

The current course checklist was downloaded from https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md. The assignment pasted by the student controls capstone-specific requirements. Editions A/B are not submitted. The student supplied the 400-point rubric on December 10: Decision-ready >=360, Strong >=340, Developing >=280, Minimal >=160. The due date remains student-reported.

## Reproduction and tests

Environment: Python 3.14; Streamlit 1.67.0; NumPy 2.5.5; pandas 3.1.2. Direct pins and a full environment lock are included. First installation attempt failed on sandbox DNS; an approved network-enabled installation succeeded. First UI test failed because Streamlit resolved its relative app path from the test directory; it was repaired to use an absolute path derived from the test file. Subsequent model/UI tests passed; see `evidence/test-log.txt`. AppTest emits a documented bare-mode ScriptRunContext warning, not an app exception.

Tests reproduce the original allocation in the base case, expose the corporate/investment contradiction, reject nonfinite shared assumptions and bad prices, reject a literal-reserve-ineligible portfolio, reject invented quotes and invalid AI units/types, retain rejected output, and operate the app's strict-reserve control. No test here runs the reserved WACC-only changed-input experiment.

Cross-component result: 20 pp annual growth haircut at unchanged 10% WACC gives $98.4012 per share versus $209.2754 base, a 52.98% decline. Assumed 50% transmission and 4% loss budget imply a 15.10% equity cap. The investment-only 40% ACWI allocation fails this constraint; the integrated grid has no feasible portfolio. Invalid inputs stop computation rather than silently carrying a prior result forward. These tests establish implementation behavior, not economic calibration.

## Named AI uses and dispositions

OpenAI Codex (GPT-6), December 1, 2026: code integration, dependency setup, tests, documentation drafts, suggested locked experiment design, and review of Purdue output. The student confirmed the recommendation on December 8; no claim is made that AI-generated prose was written without AI.

Purdue GenAI Studio, displayed model `gemma4:26b-a4b`, December 1, 2026: causal narrative interpretation into growth-haircut and WACC assumptions. API route named in manifest: `ai_component.py::interpret_scenario`; guard `validate_output`. API access without credentials returned HTTP 401. The authenticated browser manual route retained exact prompt, original output, challenge, revised output and validation. See `evidence/` files. This is a genuine model interaction, not a synthetic test fixture. The challenge was assistant-assisted, not represented as an AI-off student judgment.

The original response treated an increased equity premium as a causal fact even though the supplied hypothetical prose did not establish that change. The challenge demanded conditional language, explicit numerical/persistence assumptions and uncertainty about WACC direction. The revised interpretation is treated as a hypothetical scenario, not calibrated evidence. Structural guards cannot detect every unsupported causal claim; human review is required.

## Locked Changed-Input Record — completed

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

## Limits and decision effects

Base feasibility does not override the literal mandate failure. Corporate stress transmission is an unapproved assumption, not issuer look-through or causal estimation; bond co-stress is absent. The frozen live corporate inputs have been checked against primary filings; a refresh would require revalidation, and return/risk estimates are unstable. Current action is DEFER implementation; system verdict is REVISE. Reversal requires the conditions in the memo. Test success alone does not justify approval.

## Runtime and studio evidence

The running Streamlit agent interface verified baseline rendering, live growth-stress infeasibility, loading the authentic Purdue response, and propagation of its reviewed inputs to the committee screen. See `evidence/runtime-check.json`. The runtime review text was explicitly a test, not student signoff. The actual Purdue scenario (5 pp haircut and 11.5% WACC) gives a 24.6121% effective equity cap and no feasible grid portfolio; exact results are in `outputs/ai-scenario.json`.

The evidence graph, interface audit and exactly-three-risk failure budget are in `studio-evidence.md`. They are formative supporting evidence, not extra graded submissions. Economic calibration remains a limitation. The student-reported peer README check is documented in `student-completion-record.md`.

## December 8 continuation and final checks

The student confirmed the DEFER action / REVISE system recommendation; the AI interpretation explanation remains explicitly AI-assisted (`analyst-review.md`). The current assignment was rechecked: only the RCAC guide link changed. A targeted primary-source spot-check supports key inherited corporate input values and unit conversion (`source-spot-check.md`); the entire dataset and forecast assumptions have not been independently audited.

A new AI response now clears the previous review and approval, and saved responses are revalidated before application. Exports cannot mark a mismatched source or incomplete review as approved. Nine model/UI tests pass in a fresh local source copy (1.615 seconds); static checking reports no issues in app.py, ai_component.py and system.py. See evidence/test-log-final-dec8.txt and evidence/typecheck-dec8.txt.

The initial December 8 UI checks timed out while macOS files were offloaded to iCloud. A fully local copy and fresh Python environment resolved this; the earlier failed log is retained. This is an agent-performed cold check, not an independent human reviewer attestation. The two locked artifacts were compared to the December 1 checkpoint hashes and remain byte-identical. The numerical engine and preserved original models were not changed.

The final localhost runtime check also passed in 1.766 seconds: baseline output, cross-component infeasibility and the recorded Purdue scenario all rendered correctly. Evidence: `evidence/runtime-check-dec8.json`.

## December 10 rubric audit

The source-to-model map is in `data-lineage.md`. All 240 saved monthly prices match their raw adjusted-close observations, and all seven preserved provenance hashes match. `audit_checks.py` reproduces those checks, an independently substituted first-year FCFF answer, a synthetic 7.75% net-return / 10% volatility answer, and supplemental sensitivity results. See `evidence/rubric-checks-dec10.json`.

For the existing 20 pp growth stress, 25% transmission and an 8% budget allow 14 research candidates; the default 50% transmission and 4% budget allow none. Zero transmission restores 14 candidates. This demonstrates dependence on the disputed mapping, not calibration of it. At a fixed budget, higher transmission never relaxes the cap in the tested cases.

The standalone investment engine's 36-return window changes weights from 40/20/0/40 to 40/40/10/10 (SGOV/VGIT/VCIT/ACWI). Lowering the equity return estimate by 2 pp makes that engine infeasible; 50 bps costs leave five candidates. The inherited scenario named “Combined adverse” has 34 candidates because the shorter estimation window is not necessarily adverse; the label does not establish a worst case. These are robustness checks, not a holdout backtest.

An illustrative joint shock of losses of 1% SGOV, 5% VGIT, 8% VCIT and 20% ACWI produces a 9.4% loss on baseline weights, exceeding the proposed 4% budget. These chosen losses have no assigned probability. The app's equity-only scenario is therefore not a comprehensive portfolio loss limit. This supports DEFER / REVISE and a requirement for approved multi-asset stress testing.

After wording changes, all nine tests passed (1.120 seconds); static checking passed in three source files; the running app confirmed baseline and recorded-scenario application. Evidence: `test-log-final-dec10.txt`, `typecheck-dec10.txt`, `runtime-check-dec10.json`. These are agent-performed checks, not an independent human cold run. No numerical engine or original changed-input artifact was altered.

## Student confirmation and strengthened decision evidence

The AI-off prediction requirement is complete: the pre-run declaration, immutable prediction, execution and diagnosis are retained. On December 10, the student also reported that a fellow student checked the README on their own computer and “everything was good to go,” and confirmed completing in-class peer work. See `student-completion-record.md` for exact statements and scope. Earlier paragraphs describe the agent's checks; they do not negate the separately reported peer check.

Every live corporate opening field and the diluted share proxy now reconcile to primary filings; see `corporate-input-verification.md`. `decision_checks.py` adds a 1%-grid check and an independent continuous maximum-return bound. At the default growth-stress cap, maximum net return is only 3.244%, below the 5.5% floor: infeasibility is not merely a coarse-grid artifact. Terminal growth 2.5–4.5% gives an illustrative $187.01–$239.64 value range at 10% WACC. Comparator results and exact feasibility boundaries are in `decision-robustness.md`. These checks passed; the original locked prediction/result and numerical engines remain unchanged.
