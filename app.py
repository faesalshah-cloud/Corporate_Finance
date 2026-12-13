import streamlit as st
from run import run
st.set_page_config(page_title="Corporate Finance Studio", layout="wide", initial_sidebar_state="expanded")
st.title("Corporate Finance Studio")
st.sidebar.caption("Shah Faisal | Finance & Analytics | Portfolio demonstration")
st.sidebar.markdown("[Source code](https://github.com/faesalshah-cloud/Corporate_Finance)")
st.sidebar.info("Synthetic data only. Not financial advice or a production client system.")
st.caption('Synthetic business cases • INR million unless ratios or per-share values')
@st.cache_data(max_entries=1, show_spinner='Preparing financial datasets...')
def load(): return run()
results=load()
name=st.sidebar.selectbox('Model',list(results))
scenario=st.sidebar.selectbox('Scenario',['base','downside','upside'])
d=results[name].query('scenario == @scenario')
if name=='monte_carlo':
    import numpy as np
    counts,edges=np.histogram(d.npv,bins=30)
    st.metric('Probability of negative NPV',f'{(d.npv<0).mean():.1%}')
    st.metric('5th percentile NPV',f'{d.npv.quantile(.05):.2f}')
    import pandas as pd
    st.bar_chart(pd.DataFrame({'NPV_frequency':counts},index=(edges[:-1]+edges[1:])/2))
else:
    st.dataframe(d,hide_index=True)
    cols=list(d.select_dtypes('number').columns)
    metric=st.selectbox('Chart metric',cols)
    st.bar_chart(d[metric])
st.download_button('Download CSV',d.to_csv(index=False),name+'.csv')
