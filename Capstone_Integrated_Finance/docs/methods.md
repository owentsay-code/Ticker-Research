# Methods, assumptions and integration

Corporate calculations reuse economic FCFF (USD billions), discounted at WACC; net cash bridges enterprise to equity value; 24.285 billion shares convert to per-share value. Five rolling forecast periods are not NVIDIA fiscal years. Baseline growth: 45%, 30%, 20%, 15%, 10%. Baseline WACC: 10%; terminal growth: 3.5%. A haircut in percentage points is subtracted from each annual growth rate. Annual operating margins and working-capital ratios remain fixed. The model checks statement reconciliation and financing feasibility.

Investment estimates reuse 59 monthly returns, annualized arithmetic means and sample covariance, adjusted month-end prices labeled at month starts. Returns are net of assumed incremental annual costs; fund expenses are already embedded in prices. A 5-percentage-point allocation grid minimizes estimated variance subject to the original research rules and the added corporate constraint. This is a discrete search, not a continuous optimum. The proposed return floor is 2.5% CPI plus 3%, not an approved probability of achieving the mandate. Negative trailing 12-month ACWI momentum reduces its cap to 20%; otherwise 40%.

For base corporate value V0 and scenario value Vs:

- d = max(0, 1 − Vs / V0)
- equity scenario loss s = d × transmission
- corporate equity cap = min(40%, loss budget / s), or 40% if s = 0
- effective cap = min(corporate cap, original signal cap)
- portfolio scenario loss = ACWI weight × s

Default transmission is 50% and loss budget 4%. Both are unapproved hypothetical policy choices, not measured exposure. Bonds and SGOV have zero loss in this narrowly defined scenario; this understates a joint equity/rate/liquidity shock. No probabilities are assigned. A stronger corporate model outcome never raises the original maximum equity cap.

The bridge is intentionally contestable and visible: a single issuer DCF cannot establish a diversified equity fund shock. The committee must validate or replace the bridge before use. Modeling a direct NVIDIA position would violate the inherited eligible-instrument design, so the system does not add one.

Adapter repairs: finite/range checks before both components, explicit shared constraint, fail-closed invalid source prices, preservation of strict mandate FAIL, and bounded AI proposals with mandatory review. Original models are preserved for reproduction. Prices and source narrative should be treated as untrusted inputs.
