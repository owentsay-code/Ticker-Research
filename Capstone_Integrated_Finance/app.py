from pathlib import Path
import json
import pandas as pd
import streamlit as st
from system import Scenario,solve,DISCLOSURE,EDUCATION
from ai_component import DEFAULT_NARRATIVE,make_prompt,interpret_scenario,make_record,validate_output

def stage_record(record):
    """A new response needs a new review; never inherit a previous approval."""
    st.session_state['record']=record
    st.session_state['approved']=False
    st.session_state['review']=''

st.set_page_config(page_title='Cedar Grove | Integrated committee',page_icon=':material/account_balance:',layout='wide')
st.caption(DISCLOSURE)
st.caption(EDUCATION)
st.title('One committee. Two connected models.')
st.write('NVIDIA operating stress → corporate value decline → hypothetical equity loss → Cedar Grove allocation constraint')
st.warning('Frozen educational research. REVISE the system before decision use. DEFER implementation; 0% delegated to this process.')
page=st.segmented_control('Workspace',['Committee','Scenario analysis','Evidence'],default='Committee',key='page')
if page=='Scenario analysis':
    st.subheader('Interpret a narrative, then challenge it')
    st.write('AI proposes the causal interpretation and stress assumptions. The guard checks structure, units and quotations; you must check meaning. No output is applied automatically.')
    narrative=st.text_area('Source narrative',DEFAULT_NARRATIVE,height=150,key='narrative')
    model=st.text_input('Model ID for a manual interaction',value='gpt-oss:120b',key='manual_model')
    try:
        prompt=make_prompt(narrative)
        st.download_button('Download exact prompt',prompt,file_name='exact-prompt.txt')
        with st.expander('Exact prompt'): st.code(prompt)
        if st.button('Call Purdue GenAI Studio',key='call_ai'):
            try:
                with st.spinner('Requesting scenario interpretation…'): stage_record(interpret_scenario(narrative))
            except Exception as exc:
                st.session_state['record']=None
                st.error(f'AI unavailable ({type(exc).__name__}). Check credentials/model or use the manual protocol. No scenario applied.')
        if st.button('Load recorded Purdue response',key='load_ai'):
            saved=json.loads((Path(__file__).parent/'evidence/ai-interaction.json').read_text())
            saved['validated']=validate_output(saved['raw_output'],saved['narrative'])
            saved['guard']='PASS'
            stage_record(saved)
        raw=st.text_area('Manual route: paste the complete AI JSON output',height=180,key='raw')
        if st.button('Validate pasted output',key='validate_ai'):
            stage_record(make_record(narrative,raw,model,'Manual paste — provenance requires human verification'))
    except ValueError as exc: st.error(str(exc))
    record=st.session_state.get('record')
    if record:
        st.json(record)
        current=record['narrative']==narrative
        review=st.text_area('Your challenge, correction and validation (required)',key='review')
        approved=st.checkbox('I checked source meaning, numerical assumptions and uncertainties',key='approved')
        review_valid=current and record['guard']=='PASS' and approved and len(review.strip())>=30
        if st.button('Apply scenario',disabled=not review_valid,key='apply_ai'):
            st.session_state['wacc']=float(record['validated']['wacc_pct'])
            st.session_state['haircut']=float(record['validated']['growth_haircut_pp'])
            st.session_state['applied_record']={**record,'human_review':review,'human_approved':True}
            st.success('Scenario applied. Open Committee to inspect its effect.')
        exported={**record,'human_review':review,'human_approved':review_valid,'source_current':current}
        st.download_button('Download AI interaction evidence',json.dumps(exported,indent=2),file_name='ai-interaction.json')
elif page=='Evidence':
    for label,name in [('Decision memo','decision-memo.md'),('Validation and AI use','validation-and-ai-use.md'),('Submission checklist','submission-checklist.md'),('Manual AI protocol','manual-ai-protocol.md')]:
        with st.expander(label):
            p=Path(__file__).parent/'docs'/name
            st.markdown(p.read_text() if p.exists() else 'Document in preparation.')
else:
    with st.sidebar:
        st.header('Corporate scenario')
        st.number_input('WACC (%)',6.,20.,10.,.5,key='wacc')
        st.number_input('Annual growth haircut (percentage points)',0.,20.,0.,1.,key='haircut')
        transmission=st.slider('Hypothetical transmission to equity loss (%)',0,100,50,5,key='transmission')
        budget=st.slider('Research portfolio loss budget (%)',1,20,4,1,key='budget')
        costs=st.slider('Annual incremental costs (bps)',0,200,25,5,key='costs')
        proxy=st.checkbox('Research only: SGOV reserve proxy',True,key='proxy')
        st.caption('Transmission and loss budget are proposed research policy, not empirically estimated or board-approved.')
    x=Scenario(st.session_state.wacc/100,st.session_state.haircut,transmission/100,budget/100,costs,proxy)
    @st.cache_data(max_entries=64)
    def calculate(x,fingerprint): return solve(x)
    try: r=calculate(x,(Path(__file__).parent/'reused/data/prices.csv').read_bytes())
    except ValueError as exc:
        st.error(f'STOP: {exc}'); st.stop()
    with st.container(horizontal=True):
        st.metric('Corporate scenario value',f"${r['corporate_scenario']['per_share']:.2f}",border=True)
        st.metric('Decline vs base value',f"{r['corporate_value_decline']:.1%}",border=True)
        st.metric('Effective equity cap',f"{r['effective_equity_cap']:.1%}",border=True)
        st.metric('Feasible research portfolios',r['feasible_count'],border=True)
    st.caption('Value per share is a model output, not a current price or price forecast. Decline is relative to the reused base DCF.')
    if r['cross_component_contradiction']: st.error('Contradiction: the investment-only candidate breaches the corporate stress constraint.')
    p=r['candidate']
    if p:
        st.subheader('Conditional research allocation')
        st.bar_chart(pd.Series(p['weights'])*100,alt='Research allocation weights in percent')
        st.write(f"Estimated annual net return {p['net_return']:.2%} · annual volatility {p['volatility']:.2%} · hypothetical scenario loss {p['scenario_loss']:.2%}")
        st.dataframe(pd.DataFrame([{'Rule':k,'Pass':v} for k,v in p['checks'].items()]),hide_index=True,alt='Research rule results')
    else: st.error('No feasible portfolio on the 5-percentage-point grid. Do not loosen constraints to manufacture a recommendation.')
    st.error('Literal mandate FAIL: no cash/direct-bill reserve; benchmark, risk policy and operational controls remain unapproved or unverified.')
    st.subheader('Committee conditions and reversals')
    st.write('DEFER investment implementation. REVISE system use. Reconsider only after a real reserve implementation, approved benchmark and loss policy, defensible stress transmission, refreshed verified data, documented operating controls, and independent reproduction. The required changed-input experiment and documented AI correction are complete.')
    with st.expander('Corporate statements and integration detail'):
        st.dataframe(pd.DataFrame(r['corporate_rows'])[['year','revenue','ebit','fcff','balance_gap']],hide_index=True,alt='Five projected annual operating periods, USD billions')
        st.json({k:r[k] for k in ['inputs','corporate_value_decline','equity_scenario_loss','corporate_equity_cap','signal_cap','effective_equity_cap','data_sha256']})
    applied=st.session_state.get('applied_record')
    if applied:
        matches=applied['validated']['wacc_pct']==st.session_state.wacc and applied['validated']['growth_haircut_pp']==st.session_state.haircut
        st.caption('Recorded scenario inputs active.' if matches else 'Manual overrides: current inputs differ from the last recorded scenario.')
    st.download_button('Download committee run',json.dumps({'result':r,'ai_record':applied},indent=2),file_name='committee-run.json')
