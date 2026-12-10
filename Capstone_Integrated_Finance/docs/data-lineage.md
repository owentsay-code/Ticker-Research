# Data lineage and decision boundary

Updated December 10, 2026. This is a frozen educational snapshot, not a current market recommendation. The decision information boundary is October 22, 2026; later verification checks transcription without advancing that boundary.

| Material input | Source and date | Definition, transformation and limitation |
|---|---|---|
| Opening corporate statements | July 26, 2026 balance sheet; inherited Project 1 model, SEC/issuer links in `reused/corporate.py`; targeted verification in `source-spot-check.md` | Filing USD millions converted to USD billions. Opening assets/liabilities and statement rollforwards reconcile. Not every filing value has been independently audited. |
| Trailing corporate revenue | Fiscal 2026 annual revenue and current/prior first-half revenue | 215.938 + 177.837 - 90.805 = $302.970 billion; trailing period differs from the portfolio price window. |
| Corporate forecast | September 24, 2026 Project 1 assumptions, constants in `reused/corporate.py` | Five rolling annual periods; growth 45/30/20/15/10%; EBIT margins 64/62/60/59/58%; gross margins 74/73/72/71/70%; tax 17%; D&A 1.2%, capex 3%, incremental NWC 20%, SBC 2.2% of revenue; debt interest 4%. These are model judgments, not sourced forecasts. |
| Valuation and bridge | Same frozen corporate model | Economic FCFF discounted at 10% WACC; terminal growth 3.5%; cash + marketable securities - debt = $66.003 billion; 24.285 billion diluted weighted-average shares used as a constant proxy. Including marketable equity investments without a haircut and holding shares constant are assumptions. Annual dividends fixed at $24.285 billion; buybacks offset modeled SBC. |
| Monthly fund prices | Yahoo adjusted-close snapshot downloaded October 22, 2026 | October 2021–September 2026, 60 prices per fund and 59 returns. Raw JSON is included in `reused/data/source/`. New York timestamps mapped to month-start labels; incomplete October excluded. No filling, interpolation or cent rounding. All 240 CSV values match raw observations in the December 10 check. |
| Portfolio statistics | Frozen prices; `reused/investment.py` | Monthly price ratios minus one; arithmetic means ×12, sample covariance ×12. Adjustments reflect provider treatment of distributions/splits. 25 bps annual incremental costs subtracted separately. No historical backtest or rolling five-year target success probability is asserted. |
| Mandate and signal | Fictional `original-mandate.md`; `original-signal-data-card.md` | $2m initial value, $60k reserve, 40% fund cap, long-only. CPI 2.5% is assumed, not a downloaded CPI observation. Negative trailing 12-month ACWI momentum lowers equity cap to 20%; otherwise 40%. Neither the signal nor 60/40 reference is an approved benchmark. |
| Integration assumptions | `system.py` and `methods.md` | 50% hypothetical transmission, 4% proposed loss budget, 5-percentage-point allocation grid. Zero bond/reserve losses in the app scenario; the supplemental joint-shock check shows why this is incomplete. |
| AI narrative and response | Saved December 1 Purdue interaction and exact prompt in `evidence/` | Hypothetical narrative; original, challenge and correction retained. AI-proposed 5 pp haircut and 11.5% WACC are assumptions, not observed data. |

## Reproduction, revisions and scope

Run `python audit_checks.py` in the documented environment to compare the CSV with raw JSON, verify seven provenance hashes, check known-answer arithmetic and reproduce supplemental sensitivities. This does not rerun the completed changed-input experiment. The preserved source hashes remain in `evidence/reuse-provenance.json`; the supplemental results are in `evidence/rubric-checks-dec10.json`.

Yahoo may revise adjusted histories. A new download must be stored as a separate dated snapshot and revalidated; it must not silently replace the frozen dataset or historical experiment. Corporate and price dates differ deliberately and are disclosed; neither dataset is described as December-current. Current holdings, actual trades, taxes, payout paths and stressed liquidity are excluded or unavailable.

The case client and narrative are fictional. No client account data or credentials are required in the submitted evidence. Publicly accessible prices are third-party data, not asserted to be public-domain or covered by a newly granted redistribution license. Source attribution is retained; redistribution permission has not been independently established. That is an unresolved provenance/licensing limitation, not a verified permission claim.
