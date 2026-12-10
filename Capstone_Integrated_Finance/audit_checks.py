"""Supplemental rubric checks. Does not run or modify the locked experiment."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
from reused import corporate, investment
from system import Scenario, solve

ROOT = Path(__file__).resolve().parent


def main():
    checks = []
    prices = investment.load_prices()
    for ticker in investment.TICKERS:
        raw = json.loads((ROOT / f'reused/data/source/{ticker}_yahoo_monthly.json').read_text())['chart']['result'][0]
        observations = {}
        for stamp, value in zip(raw['timestamp'], raw['indicators']['adjclose'][0]['adjclose']):
            month = datetime.fromtimestamp(stamp, ZoneInfo('America/New_York')).strftime('%Y-%m-01')
            if month in prices.index.strftime('%Y-%m-%d'):
                assert month not in observations, (ticker, month)
                observations[month] = value
        assert len(observations) == 60
        for date, value in prices[ticker].items():
            assert abs(value - observations[date.strftime('%Y-%m-%d')]) < 1e-10
        checks.append(f'{ticker}: all 60 CSV observations match saved raw adjusted close')
    for item in json.loads((ROOT / 'evidence/reuse-provenance.json').read_text()):
        assert hashlib.sha256((ROOT / item['copy']).read_bytes()).hexdigest() == item['sha256']
    checks.append('All seven preserved source hashes match')
    # Independently calculable synthetic answer: one 100% sleeve with 8% gross
    # return, 10% volatility and 25 bps costs must yield 7.75% net and 10% vol.
    answer = investment.evaluate([1, 0, 0, 0], np.array([.08, .06, .05, .04]),
                                 np.diag([.01, .02, .03, .04]), investment.Inputs(), .4)
    assert abs(answer['net_return'] - .0775) < 1e-12
    assert abs(answer['volatility'] - .10) < 1e-12
    assert not answer['checks']['Diversified fund cap']
    checks.append('Synthetic known answer: 7.75% net, 10% volatility; concentration rejected')
    rows = corporate.project()
    first_revenue = 302.970 * 1.45
    first_fcff = first_revenue * (.64 * .83 + .012 - .03) - (first_revenue - 302.970) * .20
    assert abs(rows[0]['fcff'] - first_fcff) < 1e-10
    checks.append('Year-one FCFF agrees with independently substituted arithmetic')
    sensitivity = []
    for transmission in [0, .25, .5, 1]:
        for budget in [.02, .04, .08]:
            r = solve(Scenario(growth_haircut_pp=20, transmission=transmission, loss_budget=budget))
            sensitivity.append(dict(transmission=transmission, loss_budget=budget,
                                    cap=r['effective_equity_cap'], feasible=r['feasible_count']))
    for budget in [.02, .04, .08]:
        caps = [r['cap'] for r in sensitivity if r['loss_budget'] == budget]
        assert all(a >= b for a, b in zip(caps, caps[1:]))
    checks.append('Higher transmission never relaxes the cap at a fixed loss budget')
    stress = investment.stresses()
    baseline = solve()['candidate']
    joint_loss = sum(baseline['weights'][t] * loss for t, loss in zip(investment.TICKERS, [.01, .05, .08, .20]))
    report = dict(date=datetime.now(timezone.utc).isoformat(), reviewer='Codex agent', checks=checks,
                  transmission_budget_sensitivity=sensitivity,
                  investment_stresses={k: dict(feasible=v['feasible_count'], candidate=v['candidate']) for k,v in stress.items()},
                  illustrative_joint_shock=dict(losses={'SGOV':.01,'VGIT':.05,'VCIT':.08,'ACWI':.20},
                                               baseline_portfolio_loss=joint_loss,
                                               exceeds_proposed_4pct_budget=joint_loss > .04),
                  limitations='Scenario shocks are illustrative, not calibrated probabilities or a backtest. No locked experiment rerun.')
    (ROOT / 'evidence/rubric-checks-dec10.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
