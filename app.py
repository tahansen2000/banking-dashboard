import streamlit as st
import pandas as pd
import plotly.express as px

#datasets
df = pd.read_csv("Banking.csv")
df2 = pd.read_csv("Dailytransactions.csv")

#streamlit Setup
st.set_page_config(layout="wide")
st.markdown(
	"<h1 style = 'text-align: center;'>Customer Banking Analytics Dashboard</h1>",
	unsafe_allow_html = True)

st.divider()
st.write("")
st.markdown(
	"<h4>This is a sample dashboard built from two banking datasets. The first lets you explore account balances by branch or account type using the dropdown above the chart. The second shows daily transaction trends over time, broken down by branch, so you can compare activity across locations.</h4>",
	unsafe_allow_html = True)
st.write("")
st.divider()

#kpi bar
st.markdown(
    """
    <style>
    [data-testid="stMetric"] {
        text-align: center;
    }
    [data-testid="stMetricLabel"] {
        display: flex;
        justify-content: center;
    }
    [data-testid="stMetricValue"] {
        display: flex;
        justify-content: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)


total_balance = df["MonthlyAvgBalance"].sum()
average_balance = df["MonthlyAvgBalance"].mean()
customer_count = len(df)
branch_count = df["Branch"].nunique()

left_spacer, content, right_spacer = st.columns([1, 4, 1])

with content:
	kpi1, kpi2, kpi3, kpi4 = st.columns(4)
	kpi1.metric("Total Balance", f"${total_balance:,.0f}")
	kpi2.metric("Average Balance", f"${average_balance:,.0f}")
	kpi3.metric("Customers", customer_count)
	kpi4.metric("Branches", branch_count)

st.divider()

#bar chart summing monthlyavgbalance by branch and accounttype
col1, col2 = st.columns(2)
with col1:
	branch_account_group = st.selectbox("Group by:", ["Branch", "AccountType"])

	sum_group = df.groupby(branch_account_group)["MonthlyAvgBalance"].sum().reset_index()
	sum_group = sum_group.sort_values("MonthlyAvgBalance", ascending=True)

	fig = px.bar(
    	sum_group,
    	x=branch_account_group,
    	y="MonthlyAvgBalance",
    	title=f"Total Monthly Avg Balance by {branch_account_group}",
    	color=branch_account_group,
    	color_discrete_sequence=px.colors.qualitative.D3
	)
	fig.update_layout(
		legend=dict(font = dict(size=16)),
    	title_font_size=24
		)
	st.plotly_chart(fig)
	

#pie chart showing accounttype distribution
with col2:
	st.header("")
	account_counts = df["AccountType"].value_counts().reset_index()
	account_counts.columns = ["AccountType", "Count"]

	fig_pie = px.pie(
		account_counts,
		names = "AccountType",
		values = "Count",
		title = "Account Type Distribution",
    	color_discrete_sequence=px.colors.qualitative.D3
	)
	fig_pie.update_layout(
		title_font_size = 24,
    	legend=dict(font = dict(size=16))
	)

	st.plotly_chart(fig_pie)
	
st.divider()

#timeline graph

fig_ts = px.line(
	df2,
	x = "Date",
	y = "DailyTransactions",
	color = "Branch",
	title = "Daily Transactions Over Time by Branch",
	color_discrete_sequence=px.colors.qualitative.D3
)

fig_ts.update_layout(
	title_font_size = 24,
	legend = dict(font = dict(size = 16))
)
st.plotly_chart(fig_ts, use_container_width=True)

st.divider()

#raw data display
col3, col4 = st.columns(2)
with col3:
	st.markdown(
		"<h2 style = 'text-align: center;'>Customer Dataset</h2>",
		unsafe_allow_html = True)
	st.dataframe(df, use_container_width=True)

with col4:
	st.markdown(
		"<h2 style = 'text-align: center;'>Time Series Dataset</h2>",
		unsafe_allow_html = True)
	st.dataframe(df2, use_container_width=True)
	













