from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
ROOT=Path(__file__).parent
st.set_page_config(page_title='AgriClimate Intelligence',page_icon='🌱',layout='wide')
st.markdown('''<style>.stApp {background:#faf9f3;} [data-testid="stSidebar"] {background:#e8efe6;} h1,h2,h3 {color:#214b39;} [data-testid="stMetric"] {background:#fff;border:1px solid #d9e2d6;border-radius:12px;padding:16px;} </style>''',unsafe_allow_html=True)
cases=pd.read_csv(ROOT/'cases.csv'); graphs=pd.read_csv(ROOT/'graphs.csv'); sources=pd.read_csv(ROOT/'sources.csv')
profiles=['A cereal grown for grain, sensitive to heat during grain filling.','Rice cultivated in fields; prolonged submergence can damage susceptible varieties.','A perennial tropical palm; severe wind damage can affect production for years.','A hardy cereal also called ragi; severe moisture stress can still reduce yield.','A citrus crop grown in northeastern India; hail can damage flowers, fruit and seedlings.']
st.sidebar.title('🌱 AgriClimate')
st.sidebar.caption('ANNAM.AI • SASTRA • 2026')
page=st.sidebar.radio('Explore',['Overview','Crop intelligence','Climate impact','Visual analysis','AI strategies','Risk demonstration'])
st.sidebar.info('Historical case-study prototype • Not a live forecast')
st.title('AgriClimate Intelligence')
st.caption('Climate-Induced Crop Losses and Adaptive Strategies | SHREYA H K')
def choose():
    crop=st.selectbox('Select crop',cases.Crop.tolist()); return cases.loc[cases.Crop==crop].iloc[0]
def chart(r):
    g=graphs[graphs.Case==r['No.']].copy()
    g=g[g.Indicator!='Maximum yield reduction']
    labels=[f'{v:g}' for v in g.Value]
    if r['No.']==2: labels=['≈107,000 ha']
    elif r['No.']==3: labels=['>100,000 ha']
    elif r['No.'] in (1,5): labels=[f'{v:g}%' for v in g.Value]
    fig=px.bar(g,x='Value',y='Indicator',orientation='h',text=labels,hover_data=['Unit','Interpretation'],color_discrete_sequence=['#286749'])
    fig.update_traces(textposition='outside',cliponaxis=False)
    fig.update_layout(xaxis_title={1:'Percent of reference yield',2:'Hectares',3:'Hectares (lower bound)',4:'Yield index (reference = 100)',5:'Reported percentage'}[r['No.']],yaxis_title='',paper_bgcolor='#faf9f3',plot_bgcolor='#faf9f3',margin=dict(r=100),showlegend=False)
    fig.update_xaxes(range=[0,max(g.Value)*1.23])
    st.plotly_chart(fig,use_container_width=True)
    st.caption('Metrics are case-specific. Area figures cover multiple crops; percentages are not additive.')
if page=='Overview':
    st.header('Understanding agricultural vulnerability')
    a,b,c=st.columns(3); a.metric('Case studies',len(cases)); b.metric('States',cases.State.nunique()); c.metric('Study period','2018–2023')
    st.write('Explore historical weather-related crop damage and proposed precautions. The goal is to understand how earlier risk information could support farmers.')
    st.dataframe(cases[['Year','State','Crop','Climatic factor','Major consequence']],hide_index=True,use_container_width=True)
    st.warning('Five secondary case records; no trained or validated predictive model. Sources are retained from the project report, not independently verified.')
    st.download_button('Download case dataset', (ROOT/'cases.csv').read_bytes(),'cases.csv','text/csv')
    st.download_button('Download Excel workbook',(ROOT/'dataset.xlsx').read_bytes(),'dataset.xlsx')
elif page=='Crop intelligence':
    r=choose(); st.header(r.Crop); st.write(profiles[int(r['No.'])-1]); st.write('**Climate hazard:** '+r['Climatic factor']); st.write('**Damage:** '+r['Damage description']); st.success(r['Proposed precautions'])
elif page=='Climate impact':
    r=choose(); st.header(f'{r.State} | {r.Year}'); st.metric('Reported consequence',r['Major consequence']); st.write(r['Event description']); st.write(r['Damage description']); st.write('Reference retained from report:',sources.iloc[int(r['No.'])-1,1])
elif page=='Visual analysis':
    r=choose(); st.header(r.Crop+' — reported impact'); chart(r); st.dataframe(graphs[graphs.Case==r['No.']],hide_index=True); st.download_button('Download graph data',(ROOT/'graphs.csv').read_bytes(),'graphs.csv','text/csv')
elif page=='AI strategies':
    r=choose(); st.header('From warning to action'); st.subheader('Proposed AI methods'); st.write(r['Proposed AI solutions']); st.subheader('Proposed precautions'); st.write(r['Proposed precautions']); st.info('These methods are proposed, not implemented or evaluated in this study.')
    st.markdown('**Future workflow:** Collect weather and crop records → clean and match by location and season → train and test on separate years → evaluate predictions → communicate uncertainty and precautions.')
else:
    r=choose(); st.header('Illustrative risk assessment'); st.warning('Educational rule-based example, not a forecast, probability, or validated agricultural advisory. Inputs and thresholds are hypothetical.')
    hazard=st.select_slider('Hypothetical hazard intensity',options=['Low','Moderate','High']); exposure=st.select_slider('Hypothetical crop exposure',options=['Low','Moderate','High']); preparedness=st.select_slider('Hypothetical preparedness',options=['Low','Moderate','High'])
    levels={'Low':0,'Moderate':1,'High':2}; score=levels[hazard]+levels[exposure]+2-levels[preparedness]; label='Low' if score<=2 else 'Moderate' if score<=4 else 'High'; st.metric('Illustrative risk category',label); st.write(f'Example score: {score}/6. Intensity + exposure + (2 − preparedness). Each input is coded 0, 1 or 2; thresholds are arbitrary.'); st.write('Historical case precautions: '+r['Proposed precautions']); st.caption('For actual decisions, consult official weather warnings and local agricultural experts.')
