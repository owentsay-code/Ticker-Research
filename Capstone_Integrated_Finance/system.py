"""Integration layer over two preserved course models; no trade execution."""
import math
from dataclasses import asdict, dataclass
import numpy as np
from reused import corporate as corp, investment as inv

DISCLOSURE = 'I used OpenAI Codex (GPT-6) for implementation, testing, and drafting; Purdue GenAI Studio is the configured scenario-analysis route, with execution status recorded separately. The analysis and decision are mine.'
EDUCATION = 'Education, not investment advice.'

@dataclass(frozen=True)
class Scenario:
    wacc: float = .10
    growth_haircut_pp: float = 0.0
    transmission: float = .5
    loss_budget: float = .04
    cost_bps: float = 25.0
    reserve_proxy: bool = True


def solve(x=Scenario()):
    values=[x.wacc,x.growth_haircut_pp,x.transmission,x.loss_budget,x.cost_bps]
    if not all(math.isfinite(v) for v in values):
        raise ValueError('All shared inputs must be finite.')
    if not .06 <= x.wacc <= .20 or not 0 <= x.growth_haircut_pp <= 20:
        raise ValueError('WACC must be 6–20%; growth haircut 0–20 percentage points.')
    if not 0 <= x.transmission <= 1 or not 0 < x.loss_budget <= .2 or not 0 <= x.cost_bps <= 200:
        raise ValueError('Transmission 0–1, loss budget >0–20%, costs 0–200 bps required.')
    base=corp.value(corp.project())
    rows=corp.project(tuple(g-x.growth_haircut_pp/100 for g in corp.GROWTH))
    shocked=corp.value(rows,wacc=x.wacc)
    decline=max(0.,1-shocked['per_share']/base['per_share'])
    equity_loss=decline*x.transmission
    # Explicit hypothetical policy mapping: this is NOT ACWI look-through attribution.
    corporate_cap=min(.4, x.loss_budget/equity_loss) if equity_loss>0 else .4
    ix=inv.Inputs(cost_bps=x.cost_bps,reserve_proxy=x.reserve_proxy)
    prices=inv.load_prices()
    mu,cov,momentum,signal_cap,returns=inv.estimates(prices,ix)
    cap=min(signal_cap,corporate_cap)
    candidates=[]
    for w in inv.grid():
        p=inv.evaluate(w,mu,cov,ix,cap)
        p['scenario_loss']=float(w[3]*equity_loss)
        p['checks']['Corporate scenario loss budget']=p['scenario_loss']<=x.loss_budget+1e-9
        p['modeled_pass']=all(p['checks'].values())
        if p['modeled_pass']: candidates.append(p)
    candidate=min(candidates,key=lambda p:p['volatility']) if candidates else None
    unrestricted=inv.run(ix)
    old=unrestricted['candidate']
    contradiction=bool(old and old['weights']['ACWI']>cap+1e-9)
    return dict(inputs=asdict(x),corporate_base=base,corporate_scenario=shocked,
        corporate_value_decline=decline,equity_scenario_loss=equity_loss,
        corporate_equity_cap=corporate_cap,signal_cap=signal_cap,effective_equity_cap=cap,
        candidate=candidate,feasible_count=len(candidates),investment_only=old,
        cross_component_contradiction=contradiction,strict_mandate='FAIL',
        action='DEFER implementation; 0% of fund assets delegated to this system.',
        system_decision='REVISE before decision use; research demonstration only.',
        information_through=str((returns.index[-1]+__import__('pandas').offsets.MonthEnd(0)).date()),
        data_sha256=unrestricted['data_sha256'],corporate_rows=rows)
