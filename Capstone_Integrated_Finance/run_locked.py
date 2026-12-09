"""Run only after remote prediction verification. Refuses to overwrite evidence."""
from pathlib import Path
import argparse,hashlib,json
from datetime import datetime,timezone
from system import Scenario,solve
p=argparse.ArgumentParser();p.add_argument('--verified-prediction',type=Path,required=True);a=p.parse_args()
root=Path(__file__).parent
expected=(root/'docs/locked-prediction.md').read_bytes()
if a.verified_prediction.read_bytes()!=expected:raise SystemExit('Remote prediction does not match local prediction.')
if not (root/'docs/locked-authorship-attestation.md').exists():raise SystemExit('Missing student attestation.')
output=root/'outputs/locked-result.json'
if output.exists():raise SystemExit('Locked result already exists; do not overwrite.')
verified_at=datetime.now(timezone.utc).isoformat()
base=solve();changed=solve(Scenario(wacc=.12))
record={'prediction_commit':'a90adb838141824fdb2eff01b6986a0e50afa44f','prediction_url':'https://github.com/owentsay-code/Ticker-Research/blob/a90adb838141824fdb2eff01b6986a0e50afa44f/Capstone_Integrated_Finance/docs/locked-prediction.md','remote_bytes_verified_at_utc':verified_at,'run_finished_utc':datetime.now(timezone.utc).isoformat(),'prediction_sha256':hashlib.sha256(expected).hexdigest(),'code_sha256':{name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in ['system.py','reused/corporate.py','reused/investment.py','run_locked.py']},'base':base,'changed':changed}
with output.open('x') as f:json.dump(record,f,indent=2)
print(json.dumps({'value':changed['corporate_scenario']['per_share'],'decline':changed['corporate_value_decline'],'cap':changed['effective_equity_cap'],'feasible':changed['feasible_count'],'candidate':changed['candidate'],'action':changed['action'],'system':changed['system_decision']},indent=2))
