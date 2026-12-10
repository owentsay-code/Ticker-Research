"""Source reconciliation and independent decision-boundary checks; no locked rerun."""
import json
from pathlib import Path
import numpy as np
from reused import corporate as c, investment as inv
from system import Scenario, solve

ROOT = Path(__file__).resolve().parent


def main():
    # Transcribed from the July 26, 2026 10-Q balance sheet, USD millions.
    source = dict(cash=22443, securities=34143+42783, ar=63059,
                  inventory=31575, prepaid=3409, ppe=14285, intangibles=2998,
                  other_assets=5390+21125+12159+51157+15746, ap=15059,
                  accrued=26960, debt=1000+32366, other_liabilities=4985+10918,
                  equity=228984, revenue=215938+177837-90805)
    for key, value in source.items():
        assert abs(c.OPENING[key] - value/1000) < 1e-10, key
    assert abs(c.SHARES - 24285/1000) < 1e-10
    x=inv.Inputs()
    mu,cov,_,cap,_=inv.estimates(inv.load_prices(),x)
    # Independent continuous maximum-return bound: fill eligible sleeves in
    # descending mean-return order after allocating the minimum SGOV proxy.
    def best_return(equity_cap):
        w=np.array([.03,0.,0.,0.]); upper=np.array([.4,.4,.4,equity_cap])
        remaining=.97
        for i in np.argsort(-mu):
            add=min(remaining,max(0.,upper[i]-w[i]));w[i]+=add;remaining-=add
        return (float(w@mu-.0025) if remaining<1e-9 else float('-inf')),w
    low,high=0.,.4
    assert best_return(high)[0]>=.055
    for _ in range(60):
        mid=(low+high)/2
        if best_return(mid)[0]>=.055:high=mid
        else:low=mid
    stress=solve(Scenario(growth_haircut_pp=20))
    decline=stress['corporate_value_decline']
    continuous_min=high
    # Independent 1%-grid enumeration assesses whether 5%-grid infeasibility
    # merely reflects coarse granularity. Same economic constraints.
    weights=np.array([(a,b,d,100-a-b-d) for a in range(3,41)
                      for b in range(41) for d in range(41)
                      if 0<=100-a-b-d<=40],dtype=float)/100
    net=weights@mu-.0025
    eligible=weights[net>=.055-1e-9]
    stressed=eligible[eligible[:,3]<=stress['effective_equity_cap']+1e-9]
    assert len(eligible)>0 and len(stressed)==0
    best=eligible[np.argmin(np.einsum('ij,jk,ik->i',eligible,cov,eligible))]
    terminal_sensitivity=[dict(terminal_growth=g,**c.value(c.project(),growth=g))
                          for g in [.025,.035,.045]]
    assert all(a['per_share']<b['per_share'] for a,b in zip(terminal_sensitivity,terminal_sensitivity[1:]))
    output=dict(source_url='https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm',
        annual_revenue_source='https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm',
        checked_on='2026-12-10',opening_inputs_millions=source,opening_input_matches=True,
        shares_billions=c.SHARES,
        terminal_growth_sensitivity_at_10pct_wacc=terminal_sensitivity,
        value_excluding_marketable_equities=c.value(c.project())['per_share']-42.783/c.SHARES,
        continuous_minimum_equity_for_return_floor=continuous_min,
        continuous_transmission_boundary_at_4pct_budget=.04/(continuous_min*decline),
        original_5pct_grid_transmission_boundary=.04/(.4*decline),
        one_pct_grid=dict(base_feasible=len(eligible),growth_stress_feasible=len(stressed),
                          minimum_equity=float(eligible[:,3].min()),minimum_variance_weights=best.tolist()),
        references=inv.table(inv.run()),
        maximum_net_return_at_growth_stress_cap=best_return(stress['effective_equity_cap'])[0],
        verdict='Default growth stress remains infeasible on 1% grid and in continuous maximum-return bound. DEFER / REVISE unchanged.',
        limits='Bounds use frozen estimates and SGOV proxy; no probability or empirical transmission estimate. Original prediction/result untouched.')
    (ROOT/'evidence/decision-checks-dec10.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':
    main()
