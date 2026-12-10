I used OpenAI Codex (GPT-6) for implementation, testing, and drafting; Purdue GenAI Studio is the configured scenario-analysis route, with execution status recorded separately. The analysis and decision are mine.

Education, not investment advice.

# Cedar Grove — Integrated Financial Analysis System

**Action: DEFER implementation; delegate 0% of fund assets to this system. System decision: REVISE before decision use.** This is a fictional scholarship fund and a frozen educational analysis, not a live trading service.

## Start here

Python 3.14 and an internet connection for installation are required. Open Terminal in this folder and run:

```bash
bash run.sh
```

Open the Local URL printed by Streamlit (normally http://localhost:8501). Stop with Ctrl+C. The app starts without an API key; ordinary calculations use included data. Windows PowerShell:

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements-lock.txt
.venv\Scripts\python -m streamlit run app.py
```

The start script installs the full pinned requirements-lock.txt. The shorter requirements file lists direct dependencies. If port 8501 is busy, add `--server.port=8502` to the Streamlit command. No other project folders are needed.

## Operate the system

1. Open Committee. Read both recommendations, the corporate value and the research allocation.
2. For the ordinary cross-component demonstration, set the annual growth haircut to 20 percentage points and leave WACC at 10%. Observe the contradiction and infeasible portfolio result. This is NOT the locked experiment.
3. Uncheck the SGOV reserve proxy. A literal-mandate implementation cannot be selected.
4. Open Scenario analysis. Supply the narrative, download the exact prompt, then call the Purdue API or validate a pasted response. Review the quotation, causal claims, assumptions and uncertainties. Explain your challenge before applying the scenario. Download the evidence record.
5. Return to Committee and export the run. Manual overrides are identified if they differ from the last reviewed AI scenario.

The AI is load-bearing: its interpretation supplies the corporate growth haircut and WACC used by the valuation, which changes the investment constraint. Numerical calculations remain deterministic. A manual baseline is available for transparency, not presented as an AI-completed run.

## Architecture and reuse

`reused/corporate.py` preserves Project 1's NVIDIA linked statements and DCF. `reused/investment.py` preserves Project 2's Cedar Grove estimates, grid search and mandate checks. SHA-256 source provenance is in `evidence/reuse-provenance.json`. The published investment model matched the local source on December 1, 2026.

`system.solve` integrates these components: corporate value decline × assumed transmission = equity stress loss; loss budget / equity stress loss limits the ACWI weight. This is an explicit hypothetical policy scenario, not NVIDIA's actual contribution to ACWI or an estimated economic relationship. `ai_component.interpret_scenario` makes the Purdue API call; `validate_output` guards its output. Reused files remain unchanged; validation and integration repairs are in the adapter.

## Evidence and submission

- [Decision memo](docs/decision-memo.md)
- [Validation and AI use](docs/validation-and-ai-use.md)
- [Executed output](outputs/visible-output.md)
- [Submission checklist](docs/submission-checklist.md)
- [Manifest](docs/manifest.md)
- [Recording scripts](docs/video-scripts.md)
- [Launch-post draft](docs/launch-post.md)
- [Manual AI protocol](docs/manual-ai-protocol.md)

Run checks with `.venv/bin/python -m unittest discover -s tests -v`. Regenerate ordinary results with `.venv/bin/python build_report.py`. Neither command executes the reserved locked WACC experiment. The completed experiment preserved the student’s declared AI-off prediction in a verified GitHub commit before its run. See `docs/locked-result.md`.

Data boundary: corporate assumptions inherited from September 24, 2026 course work; prices through September 30, available October 22. Every live opening corporate input and share proxy was reconciled to primary filings on December 10. This verifies the frozen snapshot without refreshing it. Preparation date: December 1, 2026.

Purdue API setup: set `GENAI_API_KEY` and `GENAI_MODEL` in the launching terminal; `.env.example` is documentation, not an auto-loaded file. Never commit credentials. The manual protocol records the actual access failure, exact prompts, responses and review. Consult [RCAC's API guide](https://docs.rcac.purdue.edu/services/genai/api/).

The locked record is complete. The package is not submission-complete until video URLs, actual transcripts and Brightspace attachments are complete. No grade is guaranteed. Editions A/B are not submitted under the current assignment.

The app and written evidence were published on December 8, 2026 in commit `b232911af22bd72a088dfbcb5c2cc0796df05505`. See [START_HERE.md](START_HERE.md) for the remaining recording/submission steps.

## December 10 audit

See [rubric audit](docs/rubric-audit.md) and [data lineage](docs/data-lineage.md). Run `.venv/bin/python audit_checks.py` for supplemental source matching, known-answer checks and sensitivity evidence. The numerical engines and original changed-input artifacts remain unchanged. Nine tests, static checks and the updated live interface passed. If macOS has offloaded this folder, download it fully or extract a fresh repository ZIP into a local folder before setup.

The AI-off prediction and peer README check are recorded in [student completion record](docs/student-completion-record.md). See [decision robustness](docs/decision-robustness.md) for finer-grid verification, valuation sensitivities and comparators. Run `.venv/bin/python decision_checks.py` to reproduce those supplemental checks.
