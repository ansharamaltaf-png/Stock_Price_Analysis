import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Stock Market Dashboard", layout="wide")

st.title("📈 Stock Market Analysis Dashboard")

# Data load karein
@st.cache_data
def load_data():
    df = pd.read_csv('master_stocks.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
selected_stocks = st.sidebar.multiselect(
    "Select Companies", 
    options=df['Source'].unique(), 
    default=df['Source'].unique()
)

# Date filter
min_date = df['Date'].min()
max_date = df['Date'].max()
start_date, end_date = st.sidebar.date_input("Select Date Range", [min_date, max_date])

# Filtered data
filtered_df = df[(df['Source'].isin(selected_stocks)) & 
                 (df['Date'] >= pd.to_datetime(start_date)) & 
                 (df['Date'] <= pd.to_datetime(end_date))]

# Main Chart: Stock Price Over Time
st.subheader("Stock Price Comparison (Close)")
fig = px.line(filtered_df, x='Date', y='Close', color='Source', 
              title="Stock Closing Price Over Time")
st.plotly_chart(fig, use_container_width=True)

# Metric Columns
cols = st.columns(len(selected_stocks))
for i, stock in enumerate(selected_stocks):
    stock_data = filtered_df[filtered_df['Source'] == stock]
    if not stock_data.empty:
        latest_price = stock_data['Close'].iloc[-1]
        cols[i].metric(label=f"{stock} Latest Price", value=f"${latest_price:.2f}")

# Volume Analysis
st.subheader("Trading Volume")
fig_vol = px.bar(filtered_df, x='Date', y='Volume', color='Source', barmode='group')
st.plotly_chart(fig_vol, use_container_width=True)
