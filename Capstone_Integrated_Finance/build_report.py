"""Ordinary verification only. Never runs the reserved locked WACC experiment."""
from pathlib import Path
import json
from system import Scenario,solve
root=Path(__file__).parent
results={'base':solve(),'cross_component_growth_stress':solve(Scenario(growth_haircut_pp=20)),'literal_reserve':solve(Scenario(reserve_proxy=False))}
for name,r in results.items(): (root/'outputs'/f'{name}.json').write_text(json.dumps(r,indent=2)+'\n')
base=results['base']; stress=results['cross_component_growth_stress']
text=f'''# Executed research output

Ordinary verification; not the Locked Changed-Input Record.

Base corporate DCF: ${base['corporate_base']['per_share']:.4f}/share. Terminal value share: {base['corporate_base']['terminal_share']:.2%}.
Base research weights: {base['candidate']['weights']}.
Net return: {base['candidate']['net_return']:.4%}; volatility: {base['candidate']['volatility']:.4%}.

Cross-component test: subtract 20 percentage points from every annual revenue growth assumption, hold WACC at 10%.
Scenario corporate value: ${stress['corporate_scenario']['per_share']:.4f}/share; value decline: {stress['corporate_value_decline']:.4%}.
At assumed 50% transmission, equity scenario loss: {stress['equity_scenario_loss']:.4%}.
Effective equity cap: {stress['effective_equity_cap']:.4%}; feasible grid portfolios: {stress['feasible_count']}.
Contradiction detected: {stress['cross_component_contradiction']}.

Strict mandate FAIL in every case. Action: DEFER implementation, 0% delegated. System: REVISE before decision use.
Prices through {base['information_through']}; frozen corporate inputs from Project 1, not reverified current financial statements.
'''
text += '\nMaterial baseline inputs: WACC 10%; growth 45/30/20/15/10%; terminal growth 3.5%; hypothetical transmission 50%; proposed loss budget 4%; incremental annual costs 25 bps; SGOV reserve proxy enabled. Corporate balance-sheet date July 26, 2026; forecast assumptions September 24, 2026; decision snapshot October 22, 2026. Detailed definitions and limitations: ../docs/data-lineage.md.\n'
text += '\n## Completed changed-input result (read from the preserved record)\n\nWACC 10% to 12%, other baseline inputs fixed: $209.275411 to $158.257700 per share; 24.378264% decline; effective equity cap 32.816119%; zero feasible grid portfolios. Action DEFER / system REVISE unchanged. Original prediction, publication-before-run evidence and error diagnosis: [completed record](../docs/locked-result.md). This summary does not rerun or replace that experiment.\n'
(root/'outputs/visible-output.md').write_text(text)
print(text)
