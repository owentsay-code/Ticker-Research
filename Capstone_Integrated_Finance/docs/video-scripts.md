# Capstone video scripts and screen directions

Prepared December 9, 2026; interface labels and evidence updated December 10. These are AI-assisted recording scripts, not transcripts of completed recordings. Read and understand the reasoning, then use wording you can explain. Only the paragraphs marked **SAY** are narration; all other text is a production direction. Timing is approximate and includes screen changes. Rehearse once and check your actual duration.

## Recording setup — do this before all three videos

- Record your screen with your face visible in a small camera overlay. Keep the overlay away from the app sidebar, top metrics, and text being discussed. Enlarge browser text enough to read it in the recording.
- Keep these directions on a second screen, phone, or printed pages. Record the app/document window so the script is not covering your evidence.
- Turn off notifications. Use the saved public evidence files below; you do not need to show account settings or make a new Purdue API call.
- **Browser tab** means a tab across the top of your browser. **App workspace** means one of the three buttons inside the app: **Committee**, **Scenario analysis**, or **Evidence**. Evidence contains document expanders; it does not contain separate tabs for tests or the locked result.
- Open the app using the project README. Normal launch: in Terminal, `cd /Users/owentsay/Documents/Codex/Capstone_Integrated_Finance`, then `bash run.sh`. Wait for the Local URL and open it. If macOS has offloaded files, download the folder before recording. An already-tested local copy exists at `/private/tmp/capstone-dec8-verified`; it can be launched with `/private/tmp/capstone-dec8-venv/bin/python -m streamlit run /private/tmp/capstone-dec8-verified/app.py`. Temporary paths are a convenience on this machine, not the public setup instructions.
- Before each video, select **Committee** and restore the baseline below. If the sidebar is collapsed, expand it. Enter a number, then press Enter or click out of the field so the app updates.

| Sidebar control — exact label | Baseline setting |
|---|---:|
| WACC (%) | 10 |
| Annual growth haircut (percentage points) | 0 |
| Hypothetical transmission to equity loss (%) | 50 |
| Research portfolio loss budget (%) | 4 |
| Annual incremental costs (bps) | 25 |
| Research only: SGOV reserve proxy | Checked |

Baseline confirmation: corporate value **$209.28**, effective equity cap **40.0%**, **14** feasible research portfolios, and allocation **40% SGOV / 20% VGIT / 0% VCIT / 40% ACWI**. The literal-mandate failure is expected. If figures differ, restore all six settings before recording. After applying an AI scenario, changing inputs can display a manual-override caption; explain it if visible or start a fresh app session before the next recording.

## Browser-tab directory

Open only the tabs needed for that video, in the listed order. The GitHub links show actual project evidence. Use GitHub's Raw view if JSON or code is difficult to read.

| Short name used below | What to open |
|---|---|
| APP | Your running app, normally http://localhost:8501 |
| README | [README](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/README.md) |
| AI CODE | [ai_component.py](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/ai_component.py) |
| AI ORIGINAL | [Original Purdue response](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/evidence/ai-original-output.json) |
| AI CHALLENGE | [Saved challenge prompt](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/evidence/ai-challenge-prompt.txt) |
| AI CORRECTED | [Corrected Purdue response](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/evidence/ai-corrected-output.json) |
| TESTS | [Final December 10 test log](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/evidence/test-log-final-dec10.txt) |
| PREDICTION | [Immutable pre-run prediction](https://github.com/owentsay-code/Ticker-Research/blob/a90adb838141824fdb2eff01b6986a0e50afa44f/Capstone_Integrated_Finance/docs/locked-prediction.md) |
| LOCKED RESULT | [Completed locked result and comparison](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/docs/locked-result.md) |
| METHODS | [Methods and integration formulas](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/docs/methods.md) |
| SYSTEM CODE | [system.py](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/system.py) |
| MEMO | [Decision memo](https://github.com/owentsay-code/Ticker-Research/blob/main/Capstone_Integrated_Finance/docs/decision-memo.md) |

For Video 1's invalid-output demo, have the demonstration JSON near the end of this guide ready to copy. This is a deliberately altered test fixture, not a new Purdue response. Do not overwrite the authentic evidence files.

---

## Video 1 — How I built the system with AI

**Maximum: 6:00. Planned recording: about 5–5½ minutes, depending on pauses.**

Open browser tabs in this order: **README → APP → AI ORIGINAL → AI CHALLENGE → AI CORRECTED → TESTS → PREDICTION → LOCKED RESULT**. Begin on README at the top, face visible.

### 1. Opening and project reuse — approximately 0:00–0:55

**SHOW:** README, then scroll to **Architecture and reuse**. Keep the file names visible.

**SAY:**

> I used OpenAI Codex, GPT-6, for implementation, testing, and drafting, and Purdue GenAI Studio’s Gemma model for narrative scenario interpretation. The analysis and decision are mine. Education, not investment advice.
>
> This capstone connects my NVIDIA corporate-finance project with my Cedar Grove investment-management project. I reused the original corporate valuation and investment engines, and their source hashes are preserved in the evidence folder. The new integration layer passes a corporate downside result into the portfolio’s equity constraint. That connection matters because a portfolio that passes the investment model by itself can become infeasible once the corporate stress is included.

### 2. What the AI actually did — approximately 0:55–1:35

**SHOW:** Browser tab **APP** → app workspace **Scenario analysis**. Show **Source narrative**, then expand **Exact prompt**. Leave the source narrative unchanged.

**SAY:**

> The generative component interprets a hypothetical narrative about cloud customers delaying AI infrastructure orders. It proposes a causal explanation and bounded growth and discount-rate assumptions. The valuation and portfolio calculations are still deterministic code.
>
> The saved interaction used Purdue’s authenticated browser route. An unauthenticated API access check returned a 401 response, and no API key was configured. The documented manual route preserves the exact prompt, original output, challenge, and revision. I am showing that saved interaction rather than claiming to make a new AI call here.

### 3. The challenge and correction — approximately 1:35–2:30

**SHOW:** **AI ORIGINAL**; point to `mechanism`, especially “increases the equity risk premium.” Switch briefly to **AI CHALLENGE**, then **AI CORRECTED**; show `mechanism`, `assumptions`, and `uncertainties`.

**SAY:**

> The original answer described increased uncertainty as increasing the equity risk premium. Delayed orders alone do not establish that relationship or its size. The challenge asked the model to separate an inferred stress from a fact established by the narrative.
>
> The revised answer kept a five-percentage-point growth haircut and eleven-point-five-percent WACC, but explicitly identified them as assumed stress parameters. It also acknowledged that the narrative does not establish the direction or magnitude of a discount-rate change, or how long the postponement lasts.
>
> This challenge and explanation were AI-assisted. They are separate from my declared AI-off prediction in the locked experiment. The correction improved the interpretation; it did not turn the numerical shock into a calibrated forecast.

### 4. Show rejection and the review gate — approximately 2:30–3:40

**SHOW:** **APP → Scenario analysis**. In **Model ID for a manual interaction**, enter `demonstration-invalid-quote`. Paste the deliberately invalid JSON from this guide into **Manual route: paste the complete AI JSON output**. Click **Validate pasted output**. Scroll to the displayed record and point to `guard: REJECT` and `guard_reason: Quote is absent from source.`

**SAY:**

> This is a deliberately altered demonstration, not an authentic AI response. I inserted a quotation that is absent from the source. The guard rejects it, and the scenario cannot be applied. The guard also checks fields, numerical bounds, and data types. Those checks detect structural problems, but they cannot establish whether the financial reasoning is sound.

**SHOW:** Click **Load recorded Purdue response**. Scroll below the JSON to the blank review field, unchecked approval box, and disabled **Apply scenario** button. Do not fill the review or apply it in this video.

**SAY:**

> Loading the authentic saved response passes the guard, but it still requires a written review and this confirmation before application. A new response clears the earlier approval. This prevents a previous review from accidentally approving different output.

### 5. Tests and the locked experiment — approximately 3:40–4:55

**SHOW:** **TESTS**, near the bottom: nine tests and `OK`. Then **PREDICTION**, with immutable commit visible in the address bar. Finally **LOCKED RESULT**, showing the before-and-after table and diagnosis.

**SAY:**

> The saved final test run passed nine tests, including the review reset, invalid quotations, invalid shared inputs, and the cross-component contradiction. Those are automated checks. Separately, a fellow student checked my README on their own computer and it worked, as recorded in my completion statement.
>
> For the locked experiment, my declared AI-off prediction was committed to GitHub before the run. WACC increased from ten to twelve percent, with the other base inputs held fixed. The recorded value fell about twenty-four-point-four percent, and feasible portfolios fell from fourteen to zero.
>
> My predicted twenty-to-thirty-percent decline was supported. However, my prediction used the wrong recommendation labels and approximated terminal growth incorrectly. The result document diagnoses those differences while preserving my original words. The actual recommendations remained defer the action and revise the system. I am showing the completed record, not rerunning it.

### 6. Close — approximately 4:55–5:15

**SHOW:** Stay on **LOCKED RESULT**, at **Prediction comparison and diagnosis**.

**SAY:**

> AI helped build the system and interpret a narrative, but the evidence still needs financial judgment. My responsibility is to explain the assumptions, acknowledge the corrections, and defend why this system remains a research tool rather than an authorized allocation process.

---

## Video 2 — Technical overview

**Maximum: 10:00. Planned recording: about 7–8½ minutes with demonstrations.**

Open **README → APP → METHODS → SYSTEM CODE → AI CODE → TESTS → PREDICTION → LOCKED RESULT**. Have Terminal available. Start on README. Restore the baseline before recording.

### 1. Disclosure and launch — approximately 0:00–0:55

**SHOW:** README at top, then **Start here**. Switch to the Terminal showing the actual startup command and Streamlit Local URL, then open **APP → Committee**. Launch before recording if installation is slow; show the real running terminal and describe it as already started. Do not start a second server on the same port.

**SAY:**

> I used OpenAI Codex, GPT-6, for implementation, testing, and drafting, and Purdue GenAI Studio’s Gemma model for narrative scenario interpretation. The analysis and decision are mine. Education, not investment advice.
>
> This is the integrated Cedar Grove application. The README specifies Python three-point-fourteen and the command bash run dot sh. That script installs the pinned dependencies and launches Streamlit. I have already started the app, and this is its local address. The ordinary calculations use the included frozen data and run without an API key. The app has three workspaces: Committee, Scenario analysis, and Evidence.

### 2. Corporate model — approximately 0:55–1:55

**SHOW:** **APP → Committee**, sidebar and metrics. Scroll down and expand **Corporate statements and integration detail**. Show the five-year table and `balance_gap`. Then **METHODS**, first paragraph.

**SAY:**

> At baseline, WACC is ten percent and the growth haircut is zero. The corporate model produces about two hundred nine dollars and twenty-eight cents per share. This is a model valuation, not the current stock price.
>
> The reused corporate engine projects five periods of operating results and free cash flow to the firm. It discounts those cash flows at WACC, adds a terminal value, bridges enterprise value to equity value using net cash, and divides by shares outstanding. The statement table exposes revenue, operating earnings, free cash flow, and the balance-sheet reconciliation gap.
>
> The baseline growth rates are forty-five, thirty, twenty, fifteen, and ten percent, with terminal growth of three-point-five percent. About seventy-eight percent of enterprise value comes from terminal value, so the result depends heavily on long-run assumptions.

### 3. Investment model — approximately 1:55–2:55

**SHOW:** **METHODS**, investment paragraph. Switch to **APP → Committee**, allocation chart and rule table. Keep the reserve failure visible as you finish.

**SAY:**

> The investment engine estimates returns and risk from fifty-nine monthly returns. It uses annualized arithmetic means and sample covariance, with twenty-five basis points of incremental annual costs in this run.
>
> It searches allocations in five-percentage-point increments and selects the lowest estimated variance among feasible candidates. The research return floor is five-point-five percent, based on an assumed two-point-five-percent inflation rate plus three percent. A momentum rule can further restrict equities. This is a discrete research search, not a guarantee of future returns or a continuous optimum.
>
> At baseline, fourteen portfolios pass the selected research rules. The chosen weights are forty percent SGOV, twenty percent VGIT, zero VCIT, and forty percent ACWI. The literal mandate still fails because the SGOV fund is being used only as a reserve proxy; its shares are not cash or direct Treasury bills.

### 4. Integration and live contradiction — approximately 2:55–4:15

**SHOW:** **SYSTEM CODE**, `solve`, from `decline` through `cap`; or **METHODS**, the five integration formulas. Then **APP → Committee**. Set **Annual growth haircut (percentage points)** to **20**, press Enter, and keep **WACC (%) = 10**. Leave all other baseline settings unchanged. Show the metrics and contradiction message.

**SAY:**

> Here is the material connection between the models. Corporate value decline is multiplied by a hypothetical transmission factor to create an equity stress loss. The portfolio loss budget divided by that stress loss sets a corporate equity cap. The effective cap is the smaller of that limit and the existing investment signal cap.
>
> The default fifty-percent transmission and four-percent loss budget are proposed assumptions. They are not measured NVIDIA exposure inside ACWI or approved committee policy.
>
> I am now subtracting twenty percentage points from each annual growth assumption, while holding WACC at ten percent. The corporate value falls to about ninety-eight dollars and forty cents. The effective equity cap falls to about fifteen-point-one percent, and there are zero feasible research portfolios.
>
> The investment-only candidate wanted forty percent equities, which breaches the added corporate limit. The system reports the contradiction instead of silently relaxing a rule. Zero feasible portfolios means none on this grid satisfy the selected rules together; it does not prove that every possible investment strategy is impossible.

### 5. AI input and application — approximately 4:15–5:45

**SHOW:** Restore haircut to **0** on Committee. Open **AI CODE**, point to `interpret_scenario` and `validate_output`. Then **APP → Scenario analysis**. Keep the default source narrative. Click **Load recorded Purdue response**. Scroll to the review controls.

**SAY:**

> The file ai component dot py contains the Purdue call in interpret scenario and the guard in validate output. The AI interprets the narrative and proposes bounded inputs; it does not calculate the portfolio or authorize trades.
>
> I am loading the recorded Purdue response. It proposes a five-percentage-point growth haircut and eleven-point-five-percent WACC. The interpretation was corrected to acknowledge that the narrative does not establish those numbers or the direction of a discount-rate change. The source quote and numerical bounds pass the guard, but a person must still review the meaning and assumptions.

**DO:** After you have reviewed and agree with it, enter your own review or adapt the AI-assisted review note below. Check **I checked source meaning, numerical assumptions and uncertainties**. Click **Apply scenario**. Open **Committee**, show WACC **11.5**, haircut **5**, effective cap about **24.6%**, and **0** feasible portfolios. Do not check the box merely to complete the recording.

**SAY:**

> I am applying this as a hypothetical stress after reviewing those limitations. The inputs now flow into the corporate valuation and the investment constraint. The equity cap is about twenty-four-point-six percent, with no feasible grid portfolio. That is why the AI component is load-bearing: its reviewed interpretation changes inputs that affect the decision calculation. It does not establish the likelihood of this scenario.

### 6. Failure handling and verification — approximately 5:45–6:45

**SHOW:** **APP → Committee**. Restore **WACC = 10**, **haircut = 0**. Uncheck **Research only: SGOV reserve proxy**; show **0** feasible portfolios and literal mandate failure. Recheck afterward. Then **TESTS**, top test names and bottom `Ran 9 tests` / `OK`.

**SAY:**

> I have restored the baseline inputs, so these are manual overrides of the last AI scenario. Now I am removing the research reserve proxy. The app no longer selects a portfolio, because this instrument universe does not implement the literal reserve requirement.
>
> The saved nine-test run also checks invalid prices, nonfinite shared inputs, invalid AI output, baseline reproduction, and the review controls. The final local runtime and static checks passed. An earlier cloud-offloaded copy caused runtime timeouts; a fully local copy resolved that issue. A fellow student also checked the README on their own computer successfully. These checks support usability, not investment suitability.

### 7. Locked evidence and limits — approximately 6:45–7:50

**SHOW:** **PREDICTION** briefly, then **LOCKED RESULT** before-and-after table. Finish on **APP → Evidence**, expand **Validation and AI use**, or return to **Committee** conditions.

**SAY:**

> The locked experiment is separate from both live demonstrations. The prediction was published before the saved WACC change from ten to twelve percent. Value fell twenty-four-point-four percent, the equity cap fell to about thirty-two-point-eight percent, and the feasible set became empty. The record preserves the prediction and explains its errors. I am not replacing that evidence with a new run.
>
> The main limitations are frozen source data, a contestable transmission rule, a coarse allocation grid, unstable historical estimates, and omitted joint bond and liquidity stresses. A supplemental one-percent allocation grid and a continuous return bound confirm that the default growth-stress failure is not just caused by grid rounding. Those checks do not establish economic calibration.
>
> My recommendation is to defer investment implementation and revise the system. Approval would require an eligible reserve, approved policy, verified inputs, defensible stress assumptions, operating controls, and acceptance testing of the revised system.

---

## Video 3 — Committee presentation

**Maximum: 8:00. Planned recording: about 5–6 minutes.**

Open **APP → AI CORRECTED → LOCKED RESULT**. Restore the baseline. **The first recorded frame must show the running app on Committee with your face visible.** Begin speaking while the app is already visible; do not open with a title slide or the script.

### 1. Opening and committee decision — approximately 0:00–0:55

**SHOW:** **APP → Committee**, top warning, baseline metrics, and sidebar.

**SAY:**

> I used OpenAI Codex, GPT-6, for implementation, testing, and drafting, and Purdue GenAI Studio’s Gemma model for narrative scenario interpretation. The analysis and decision are mine. Education, not investment advice.
>
> My recommendation has two parts. First, defer investment implementation and delegate zero percent of the fictional Cedar Grove fund to this process. Second, revise the system before approving it for decision use. This is not an instruction to liquidate existing holdings, because those holdings have not been supplied.
>
> The system is useful because it exposes a conflict between a corporate stress and a portfolio proposal. However, unresolved mandate and evidence gaps prevent allocation authority today.

### 2. Live evidence — approximately 0:55–2:00

**SHOW:** Scroll briefly to the baseline allocation, then return to the top. Set **Annual growth haircut (percentage points) = 20**; keep **WACC (%) = 10**, transmission **50**, budget **4**, costs **25**, proxy checked. Show metrics and contradiction message. The metric rounds the cap to **15.1%**.

**SAY:**

> The baseline research portfolio holds forty percent global equities. I am now reducing each annual corporate growth assumption by twenty percentage points, while holding the discount rate fixed.
>
> Corporate value falls from about two hundred nine dollars to ninety-eight dollars per share. Under the assumed transmission rule, that decline becomes an equity stress loss of about twenty-six-point-five percent. With a four-percent portfolio loss budget, the system allows only about fifteen-point-one percent equities.
>
> The original forty-percent equity allocation breaches that limit. No portfolio on the five-point grid satisfies all the selected rules. That is a useful decision result: the committee needs to examine the assumptions and policy trade-offs rather than accept an allocation that hides the conflict.

### 3. Why even the baseline is not ready — approximately 2:00–2:45

**SHOW:** Stay on **Committee** and scroll to **Literal mandate FAIL**. Then select **Evidence**, expand **Decision memo**, and show the reserve and policy paragraphs.

**SAY:**

> There is also a separate mandate problem, even without the corporate stress. The fictional fund requires sixty thousand dollars for its next four quarterly scholarship payments in eligible cash or direct Treasury bills. The research model uses SGOV shares as a proxy. That does not satisfy the literal reserve wording.
>
> Benchmark approval, risk policy, turnover controls, payout execution, and stressed liquidity also remain unresolved or unverified. A mathematically feasible research allocation would not, by itself, resolve those requirements.

### 4. AI evidence and sensitivity — approximately 2:45–3:45

**SHOW:** Browser tab **AI CORRECTED**, assumptions and uncertainties. Then **LOCKED RESULT**, result table and diagnosis.

**SAY:**

> AI contributed a narrative interpretation and proposed stress inputs. The original explanation was challenged because delayed orders do not establish a higher equity risk premium. The revision identifies the numerical shocks as assumptions and acknowledges uncertainty about the discount rate. The correction is documented and was AI-assisted. Passing a quotation and format guard does not establish economic truth.
>
> A separate locked experiment tested a discount-rate change. My declared AI-off prediction was committed before the run. Increasing WACC from ten to twelve percent reduced value by about twenty-four-point-four percent and eliminated feasible grid portfolios. The predicted decline was supported, while the record explains the incorrect recommendation labels and terminal-growth approximation in my prediction. The two-part recommendation remained unchanged.

### 5. Limits and conditions for reconsideration — approximately 3:45–4:55

**SHOW:** Return to **APP → Committee**, scroll to **Committee conditions and reversals**. Leave that section visible.

**SAY:**

> These results do not establish future returns, stress probabilities, or a causal relationship between NVIDIA’s valuation and global equity losses. The fifty-percent transmission factor and four-percent loss budget are proposed assumptions. The scenario also omits simultaneous losses in bonds and the reserve proxy. Corporate values depend heavily on terminal value, and the source inputs are frozen educational data.
>
> I would reconsider investment implementation after establishing the eligible reserve, approving the benchmark and loss policy, verifying current inputs, validating or replacing the stress mapping, and demonstrating feasibility under approved assumptions.
>
> The changed-input record, AI correction and peer README check are complete. I would reconsider system approval after revised assumptions and operating controls pass committee acceptance testing. Those controls include quarterly compliance reviews, annual rebalancing, and approval before exceeding the turnover limit. New data failures, broken reconciliation, misrepresented source meaning, or policy breaches would suspend reliance.

### 6. Committee ask — approximately 4:55–5:15

**SHOW:** Stay on **Committee conditions and reversals** with your face visible.

**SAY:**

> The fund has a ten-year planning horizon and a rolling five-year return objective. Supplemental checks show that changing the estimation window changes the allocation substantially, and an illustrative joint fund shock loses nine-point-four percent. Those findings reinforce the need for revisions.
>
> My committee request is to authorize revisions and committee acceptance testing. The system can support discussion today, but it should receive no allocation authority. Revisit that decision only when the reserve, policy, evidence, and operating conditions are met.

---

## Copy-ready material for demonstrations

### Video 1: deliberately invalid quote test

Paste this entire JSON object into the manual-output box. It is an invented test fixture, not Purdue evidence. Expected display: `guard: REJECT`; reason: `Quote is absent from source.`

```json
{
  "growth_haircut_pp": 5.0,
  "wacc_pct": 11.5,
  "mechanism": "Demonstration only: a hypothetical delay may reduce modeled growth.",
  "source_quote": "This quotation is deliberately absent from the narrative.",
  "assumptions": ["The numerical shocks are assumed only for this guard demonstration."],
  "uncertainties": ["This demonstration does not establish an economic forecast."]
}
```

### Video 2: AI-assisted review note to understand and adapt

Only use this after you have reviewed the source and agree with the interpretation. This is an AI-assisted draft, not an AI-off statement.

> Delayed orders do not establish a higher equity risk premium or a numerical WACC change. The corrected response treats the 5-percentage-point growth haircut, its five-year persistence, and 11.5% WACC as hypothetical assumptions. The source quote matches, but these numbers are not calibrated forecasts. I accept this only as a research stress, not as evidence of its likelihood or permission to allocate funds.

## Keep the three scenarios distinct

| Scenario | WACC | Growth haircut | Expected key result | How to present it |
|---|---:|---:|---|---|
| Baseline | 10% | 0 pp | $209.28; 40.0% cap; 14 feasible | Starting state |
| Cross-component growth test | 10% | 20 pp | $98.40; 15.1% cap; 0 feasible | Change live in Videos 2 and 3 |
| Recorded Purdue scenario | 11.5% | 5 pp | About 24.6% cap; 0 feasible | Load, review, and apply in Video 2 |
| Completed locked experiment | 12% | 0 pp | $158.26; about 32.8% cap; 0 feasible | Show saved prediction/result; do not rerun |

## After recording

1. Check actual durations: Video 1 at most 6:00; Video 2 at most 10:00; Video 3 at most 8:00. Planned section times above are not actual evidence timestamps.
2. Confirm your face is visible, both disclosures open each recording, figures are legible, and Video 3 begins with the app running.
3. Upload each video as YouTube Unlisted or Public. Enable captions and correct WACC, FCFF, SGOV, VGIT, VCIT, ACWI, percentages, and dollar values.
4. Save the actual spoken transcripts as `transcript-video-1.txt`, `transcript-video-2.txt`, and `transcript-video-3.txt`. Do not submit this script as if it were a transcript without matching it to the recordings.
5. Supply the three URLs and actual transcripts for duration, timestamp, manifest, access, and final submission checks.
