import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout='wide', page_title='Survey Analytics Dashboard')

st.title('📊 Survey Analytics Dashboard')

# Load data inside Streamlit (Since Google Drive is unavailable on Community Cloud, remember to upload your CSV to your GitHub repository and change this path to point to your GitHub raw URL or keep it relative in the repo!)
@st.cache_data
def load_data():
    # Replace this with your relative GitHub CSV path or direct raw link when deploying
    # e.g., 'Untitled form (Responses) - Form Responses 1.csv'
    try:
        return pd.read_csv('Untitled form (Responses) - Form Responses 1.csv')
    except:
        # Fallback local testing path
        return pd.read_csv('/content/drive/MyDrive/Untitled folder/Untitled form (Responses) - Form Responses 1.csv')

df = load_data()
df.columns = df.columns.str.strip()

# Sidebar filters
st.sidebar.header('Filters')
# Dynamically generate filters based on first few categorical columns
categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
selected_filter = {}

for col in categorical_cols[:2]:  # Use first 2 categorical columns as filters
    options = ['All'] + list(df[col].dropna().unique())
    selected_filter[col] = st.sidebar.selectbox(f'Filter by {col}', options)

filtered_df = df.copy()
for col, val in selected_filter.items():
    if val != 'All':
        filtered_df = filtered_df[filtered_df[col] == val]

# Metrics KPI
st.subheader('Key Overview')
kpi1, kpi2 = st.columns(2)
kpi1.metric(label='Total Responses', value=len(filtered_df))

# Interactive Visualizations
st.subheader('Analytical Charts')
col1, col2 = st.columns(2)

# Chart 1: Distribution of Responses
if len(categorical_cols) > 0:
    target_col = categorical_cols[0]
    fig1 = px.histogram(filtered_df, x=target_col, title=f'Distribution of {target_col}', color_discrete_sequence=px.colors.qualitative.Set2)
    col1.plotly_chart(fig1, use_container_width=True)

# Chart 2: Correlation / Counts
if len(categorical_cols) > 1:
    target_col_2 = categorical_cols[1]
    fig2 = px.pie(filtered_df, names=target_col_2, title=f'Proportion of {target_col_2}', hole=0.4)
    col2.plotly_chart(fig2, use_container_width=True)
