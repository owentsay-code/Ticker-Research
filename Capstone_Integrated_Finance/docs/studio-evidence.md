# Evidence graph and interface review

## Material claim traceability

| Claim | Decision use | Component | Source/as-of | Convention/units | Calculation/output | Test/result | Owner | Reversal trigger |
|---|---|---|---|---|---|---|---|---|
| Base value $209.28 is assumption-dependent | Do not treat as market evidence | Project 1 DCF | September 24 assumptions; live historical inputs verified December 10 | FCFF USD bn; shares bn | outputs/base.json | Statement reconciliation passes; terminal share 78.03% | Analyst | Verified facts or assumptions change |
| Base research weights 40/20/0/40 | Conditional comparison only | Project 2 | Prices through September 2026 | Monthly returns, annualized means/covariance | outputs/base.json | Reproduces preserved model | Analyst | New prices/costs/policy |
| Corporate stress invalidates investment-only candidate | Defer implementation | Integration adapter | Hypothetical growth stress | 20 pp haircut, 50% transmission, 4% loss budget | outputs/cross_component_growth_stress.json | Effective cap 15.10%; infeasible | Analyst/committee | Approved different mapping or objectives |
| Literal reserve fails | Prevent authorization | Mandate | Original Lab 13 mandate | Cash/direct bills vs ETF shares | original-mandate.md | Strict mode has no feasible portfolio | Committee | Implement eligible reserve and retest |
| AI proposes interpretable but uncalibrated shocks | Research scenario only | Purdue + guard | December 1 interaction | Growth pp; WACC percent | evidence/ai-interaction.json | Structural pass; semantic correction retained | Analyst | Unsupported meaning or source change |
| WACC-only shock tightens feasible set | Validate integration | Locked experiment | Pre-run a90adb8 | 10% →12%, all else fixed | outputs/locked-result.json | 24.38% value decline; no feasible candidate | Student | Independent reproduction disagrees |
| System requires revision | Withhold decision authority | Governance | Current evidence gaps | No trade execution | decision-memo.md | Explicit limitations retained | Committee | Source, policy, controls and independent review complete |

## Interface audit

| Interface | Expected contract | Actual | Failure consequence | Repair/qualification |
|---|---|---|---|---|
| NVIDIA → ACWI | Same identified economic scenario | Single issuer vs diversified world equity fund | False causal precision | Explicit uncalibrated transmission parameter; system REVISE |
| Corporate valuation scale | USD bn / shares bn = USD/share | Consistent | 1,000× scale error if mixed | Reuse original scale; trace values and hashes |
| Narrative → model | Growth haircut in pp; WACC percent | Guard converts percent to fraction | Decimal interpreted as percent | Reject WACC 0.1 in percent field; bound/type tests |
| Data → estimates | Consecutive month-start labels for completed monthly prices | Sep 1 label represents Sep month-end | Apparent information date confusion | Display September 30; original data card retained |
| Reserve → mandate | Cash/direct bills only | SGOV ETF proxy | False compliance verdict | Strict FAIL remains regardless of proxy checkbox |
| Scenario → solver | Same input object, version and data | Adapter passes one computed cap | Stale disagreement hidden by UI | Export inputs/hashes; nonfinite-input rejection; runtime flow test |

## Three-slot failure budget

| Priority | Failure mode | Evidence/uncertainty | Decision impact | Decisive test | Response/owner |
|---:|---|---|---|---|---|
| 1 | Wrong or stale corporate facts and unjustified issuer-to-fund mapping | Inherited sources; transmission assumed | Risk cap could be economically meaningless | Independently verify each material corporate fact and estimate/stress the actual fund exposures | Analyst verifies; committee approves mapping or withdraws use |
| 2 | Reserve proxy mistaken for compliant implementation | ETF shares vs explicit mandate wording | Portfolio cannot satisfy payout reserve policy | Inspect proposed holdings, eligible cash/direct bills and payout controls | Committee implements reserve and retests before allocation |
| 3 | AI narrative meaning/units accepted without challenge | Initial equity-premium assertion unsupported | Unjustified shocks propagate through both models | Compare quote and assumptions to source, run semantic challenge and invalid-output tests | Analyst reviews; block invalid output and retain corrections |

No claim of independent confirmation comes from two outputs sharing the same inherited inputs. The integration test checks propagation, not source truth. The student reported a successful peer README check on the peer's own computer and completed in-class peer work; see `student-completion-record.md`. The videos remain to demonstrate personal explanation and operation.
