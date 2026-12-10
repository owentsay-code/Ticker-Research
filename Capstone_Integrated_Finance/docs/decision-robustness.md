# Decision robustness and interpretation

Reproduce with `python decision_checks.py`; outputs are in `evidence/decision-checks-dec10.json`. These are supplemental ordinary checks, not a replacement for the completed changed-input experiment.

## What the scenario establishes

The transmission factor is a conditional stress parameter, not an estimated NVIDIA-to-ACWI causal coefficient. The 4% loss budget is a policy proposal. The decision problem is whether this system is ready to receive allocation authority. The literal reserve failure and unresolved policies support DEFER / REVISE even at zero transmission. The recommendation therefore does not require proving that transmission equals 50%.

For the 20 pp growth stress, the 5%-grid needs 40% equity to meet the return floor. At a 4% budget, transmission above 18.875% removes all feasible candidates. The separately calculated continuous boundary is 20.896%: continuous allocations need at least 36.132% equity. At the app's 50% transmission, the 15.10% equity cap allows at most 3.244% estimated annual net return, below 5.5%. The default contradiction persists even without allocation rounding. A 1%-grid independently has zero stressed candidates versus 528 at baseline; its baseline minimum-variance weights are 40/22/0/38, so the app's 40/20/0/40 is correctly described as a discrete optimum.

The committee can challenge the mapping using these thresholds. Reducing transmission sufficiently can restore conditional research feasibility; it cannot fix reserve eligibility or grant policy approval. The parameter range is a sensitivity exercise, not a confidence interval. No probability, holdout performance or calibrated forecast is claimed.

## Terminal assumptions and bridge

At fixed 10% WACC, terminal growth of 2.5%, 3.5% and 4.5% produces $187.01, $209.28 and $239.64 per share. This $187–$240 illustrative range is conditional on otherwise unchanged assumptions; it is not a price target or statistical interval. Excluding marketable equities from the bridge lowers baseline value to $207.51. These separate checks challenge terminal dependence and bridge convention without changing the frozen baseline.

## Comparators

| Research comparator | Annual net estimate | Annual volatility | Why it does not authorize allocation |
|---|---:|---:|---|
| Equal weight | 3.6510% | 6.5134% | Below 5.5% research return floor; literal reserve fails |
| 60% ACWI / 40% VCIT reference | 6.7913% | 11.5367% | Exceeds concentration/equity cap and lacks reserve |
| Constrained 5%-grid candidate | 5.7309% | 6.7143% | Conditional research pass; literal mandate still fails |

The 60/40 reference is not a board-approved benchmark and is not an eligible competing recommendation. Results use the same frozen sample and cost convention; higher estimated return does not demonstrate superior out-of-sample performance.

## Decision conditions

The action remains 0% delegated until eligible reserves, approved benchmark and risk policy, feasible multi-asset stresses and operating controls exist. The completed peer README check supports usability. Future committee acceptance of a revised system includes reproduction of that revised version and validation of its approved inputs; this is distinct from an unfinished course peer-check requirement.
