# Recording scripts — drafts, not recorded transcripts

Read the two opening statements aloud in every video. Keep your face visible on camera. Record the screen at readable resolution. YouTube visibility must be Unlisted or Public, never Private; enable captions and correct substantive errors. Save actual narration as `docs/transcript-video-1.txt`, `docs/transcript-video-2.txt`, and `docs/transcript-video-3.txt` after recording. Do not rename these drafts as transcripts without checking them against the recordings.

The timecodes below are recording plans, not actual video timestamps. Use your own words and update unresolved evidence before recording. The prescribed limits are maxima, not targets.

## Video 1 — Building an integrated system with AI (target 4–5 minutes; maximum 6:00)

**0:00 — Read:** “I used OpenAI Codex, GPT-6, to develop, test and draft this capstone, and Purdue GenAI Studio’s gemma4:26b-a4b for narrative scenario interpretation. The analysis and decision are mine. Education, not investment advice.”

**0:25 — Show README and reused folder.** “This project combines my prior NVIDIA corporate model and Cedar Grove investment model. I preserved the original files and recorded their hashes. The integration layer changes the feasible portfolio set using a corporate downside scenario. I did not build a third disconnected calculator.”

**1:05 — Show AI component and exact prompt.** “The deterministic code computes statements, valuation and portfolio constraints. Purdue interprets narrative meaning and proposes stress assumptions. That is the generative component. The API was unavailable without a configured key, returning 401, so I used the authenticated browser manual route and retained exact evidence.”

**1:45 — Show original output, challenge and corrected output.** “The initial response treated a higher equity risk premium too confidently. The narrative did not establish that. The challenge asked for conditional causal language and explicit assumptions. The revision retained a hypothetical 5-point growth haircut and 11.5% WACC while acknowledging that the source did not calibrate either number. This review was AI-assisted; it is not my AI-off experiment prediction.”

**2:40 — Demonstrate guard.** Paste a copy with a nonexistent source quote into the app. Show REJECT, then load the authentic corrected response. Explain that correct JSON does not establish economic truth. Show the review checkbox and written-review requirement before application.

**3:25 — Show tests and development correction.** Explain the repaired AppTest path, rejected shared input and preserved mandate failure. Describe the limits of automated checks.

**4:00 — Show the completed locked evidence.** Identify your prediction, pre-run immutable GitHub commit a90adb8, and recorded WACC 10% → 12% result. Value fell 24.38% and the feasible set became empty. Explain the corrected recommendation labels: DEFER the action and REVISE the system, unchanged.

**4:35 — Close.** “I am responsible for adopting or revising the analysis. The useful contribution of AI was speed and interpretation; the committee still needs evidence and policy judgment.”

## Video 2 — Technical overview (target 6–8 minutes; maximum 10:00)

**0:00 — Read:** “I used OpenAI Codex, GPT-6, for implementation, testing and drafting, and Purdue GenAI Studio’s gemma4:26b-a4b for scenario interpretation. The analysis and decision are mine. Education, not investment advice.”

**0:25 — Start procedure.** Show the project folder, README and `bash run.sh`. Explain Python 3.14, dependency pins, no-key baseline operation and local data. Open Committee.

**1:10 — Trace the corporate model.** Show baseline growth, WACC, statement reconciliations and $209.28 model value. Explain economic FCFF, net-cash bridge, shares and terminal-value dependence. Identify inherited source verification as unfinished for real decision use.

**2:05 — Trace the investment model.** Explain 59 monthly returns, arithmetic annualization, covariance, costs, momentum cap, 5-point grid and conditional 5.5% floor. Show the 40/20/0/40 base allocation. Explain the strict reserve failure.

**3:00 — Trace integration.** Show the decline → assumed equity loss → equity cap formulas. Explain 50% transmission and 4% budget as contestable policy assumptions. No claim of actual NVIDIA look-through is made.

**3:50 — Execute the cross-component test live.** Set growth haircut to 20, WACC 10. Show the $98.40 corporate value, 15.10% effective equity cap and zero feasible portfolios. Explain the contradiction with the investment-only allocation. Reset afterward.

**4:45 — AI route and validation.** Show the file/function, exact prompt, saved genuine response, challenge and bounds. Apply the reviewed scenario only after your own review. Explain why manual overrides are labeled and why a source mismatch prevents application.

**5:45 — Failure handling and tests.** Show test results, strict-reserve mode, nonfinite shared-input rejection and invalid quote rejection. Distinguish these from the locked experiment. Show the preserved pre-run prediction and completed locked result.

**6:40 — Limitations and monitoring.** Explain frozen facts, uncalibrated transmission, omitted bond co-stress, grid coarseness, unstable return estimates and operational controls. End with DEFER action / REVISE system and concrete reversal conditions.

## Video 3 — Committee presentation (target 5–6 minutes; maximum 8:00)

**FIRST FRAME:** App already running live, your face visible. Do not start with a title slide.

**0:00 — Read while app is visible:** “I used OpenAI Codex, GPT-6, for implementation, testing and drafting, and Purdue GenAI Studio’s gemma4:26b-a4b for scenario interpretation. The analysis and decision are mine. Education, not investment advice.”

**0:25 — Recommendation.** “I recommend deferring implementation, with zero assets delegated to this process, and revising the system before decision use. This is not a recommendation to liquidate holdings we have not observed.”

**0:55 — Live demonstration.** Set growth haircut to 20, WACC 10. “The corporate stress is now passed into the portfolio constraint. The original portfolio wants 40% equities; the integrated stress permits only about 15.10%. No portfolio on the grid satisfies all selected rules.”

**1:50 — Explain implications.** “The committee must decide whether the stress assumptions, loss budget or return objective should change. The system will not silently loosen them. Even the base portfolio fails the literal reserve rule, because fund shares are not direct bills or cash.”

**2:40 — AI evidence.** Briefly show the real prompt/response and correction. “AI interpreted the narrative; its numerical shock is an assumption. The guard checks format and quotation. Review corrected an unsupported causal claim.”

**3:20 — What the system cannot establish.** Future returns, calibrated causal transmission, stress probabilities, current tradeability, actual liquidity and unobserved holdings compliance. Explain terminal-value dependence and frozen source data.

**4:05 — Conditions and reversals.** Implement eligible reserve; approve benchmark/loss policy; verify sources and transmission; document operational controls; independently reproduce the model and review the completed locked experiment. New input failures or policy breaches suspend reliance. Show the recorded prediction/result comparison.

**5:00 — Committee ask.** “Authorize revisions and independent review, not allocation authority. Reconsider the action only when those conditions are met and the approved research constraints are feasible.”

## Before upload

Verify actual durations, correct captions (FCFF, WACC, ACWI, SGOV, percentages), attach actual transcripts, fill real YouTube URLs/timestamps in the manifest, and test access logged out. Do not reuse Project 2 recordings: these are capstone-specific and must show this system.

## Plain-language AI review note

See analyst-review.md: delayed orders do not prove investors demand a higher return. The AI numbers describe an assumed stress, not a measured forecast. Be able to explain that distinction in your own words.
