import json,unittest
from pathlib import Path
from dataclasses import replace
from unittest.mock import patch
from system import Scenario,solve
from ai_component import validate_output,DEFAULT_NARRATIVE,make_record

class SystemTests(unittest.TestCase):
    def test_base_reproduces_prior_investment(self):
        r=solve(); self.assertEqual(r['candidate']['weights'],r['investment_only']['weights'])
        self.assertAlmostEqual(r['corporate_value_decline'],0)
        self.assertEqual(r['strict_mandate'],'FAIL')
    def test_cross_component_contradiction(self):
        r=solve(Scenario(growth_haircut_pp=20))
        self.assertTrue(r['cross_component_contradiction'])
        self.assertLess(r['effective_equity_cap'],.4)
        self.assertIsNone(r['candidate'])
    def test_shared_input_nonfinite(self):
        for key in ['wacc','growth_haircut_pp','transmission','loss_budget','cost_bps']:
            with self.assertRaises(ValueError): solve(replace(Scenario(),**{key:float('nan')}))
    def test_bad_price_rejected(self):
        from reused import investment
        p=investment.load_prices(); p.iloc[0,0]=0
        with patch('reused.investment.pd.read_csv',return_value=p):
            with self.assertRaises(ValueError): solve()
    def test_literal_reserve(self): self.assertIsNone(solve(Scenario(reserve_proxy=False))['candidate'])
    def test_guard_rejects_bad_quote_units_bool(self):
        obj={'growth_haircut_pp':5,'wacc_pct':10,'mechanism':'Delayed orders slow sales.',
            'source_quote':'cloud customers postpone','assumptions':['Numerical haircut is an assumption.'],'uncertainties':['Timing is not established.']}
        self.assertEqual(validate_output(json.dumps(obj),DEFAULT_NARRATIVE),obj)
        for change in [{'source_quote':'invented quotation'},{'wacc_pct':.1},{'growth_haircut_pp':True},{'wacc_pct':float('nan')},{'trade':'BUY'}]:
            with self.assertRaises(ValueError):validate_output(json.dumps(obj|change),DEFAULT_NARRATIVE)
    def test_rejected_output_preserved(self):
        r=make_record(DEFAULT_NARRATIVE,'{"bad":1}','synthetic-test','test fixture')
        self.assertEqual(r['guard'],'REJECT'); self.assertEqual(r['raw_output'],'{"bad":1}')
    def test_app_and_strict_reserve(self):
        from streamlit.testing.v1 import AppTest
        at=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py')).run(timeout=20)
        self.assertFalse(at.exception)
        at.checkbox(key='proxy').uncheck().run()
        self.assertFalse(at.exception)
        self.assertTrue(any('No feasible' in e.value for e in at.error))

    def test_ai_review_is_bound_to_each_response(self):
        from streamlit.testing.v1 import AppTest
        at=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py')).run(timeout=30)
        at.segmented_control(key='page').set_value('AI scenario review').run()
        at.button(key='load_ai').click().run()
        self.assertTrue(at.button(key='apply_ai').disabled)
        at.text_area(key='review').set_value('Test review only: quote checked and numerical stresses are assumptions.').run()
        at.checkbox(key='approved').check().run()
        self.assertFalse(at.button(key='apply_ai').disabled)
        at.button(key='apply_ai').click().run()
        at.segmented_control(key='page').set_value('Committee').run()
        self.assertEqual(at.number_input(key='wacc').value,11.5)
        self.assertEqual(at.number_input(key='haircut').value,5.0)
        at.segmented_control(key='page').set_value('AI scenario review').run()
        at.button(key='load_ai').click().run()
        self.assertFalse(at.checkbox(key='approved').value)
        self.assertTrue(at.button(key='apply_ai').disabled)
        at.text_area(key='raw').set_value('{"bad":1}').run()
        at.button(key='validate_ai').click().run()
        self.assertEqual(at.session_state['record']['guard'],'REJECT')
        self.assertTrue(at.button(key='apply_ai').disabled)
        self.assertFalse(at.exception)

if __name__=='__main__':unittest.main()
