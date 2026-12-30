from pathlib import Path
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Retail performance", layout="wide")
root = Path(__file__).parent
data = pd.read_csv(root / "clean.csv")
st.caption("RETAIL ANALYTICS   /   2025   /   SIMULATED DATA")
st.title("Revenue and profitability")
cats = st.multiselect("Filter by category", sorted(data.category.unique()), placeholder="All categories")
d = data[data.category.isin(cats)] if cats else data
net, gp = d.net.sum(), d.gp.sum()
for col, name, value in zip(st.columns(4), ["Net sales", "Gross profit", "Gross margin", "Average order value"],
                            [f"${net:,.2f}", f"${gp:,.2f}", f"{gp/net:.1%}", f"${net/d.order.nunique():,.2f}"]):
    col.metric(name, value)
st.caption("Order value includes fully returned orders. Filtered figures count only sales in selected categories.")
st.subheader("Monthly performance")
st.line_chart(d.groupby("month")[["net","gp"]].sum().rename(columns={"net":"Net sales","gp":"Gross profit"}),
              color=["#E67738","#087364"], y_label="USD")
a,b = st.tabs(["Categories","Customer cohorts"])
for tab,key in [(a,"category"),(b,"cohort")]:
    with tab:
        if key == "cohort":
            st.caption("Customers grouped by first purchase month across all categories. Earlier cohorts have more time to accumulate sales.")
        t = d.groupby(key).agg(Sales=("net","sum"), Profit=("gp","sum"), Refunds=("refund","sum"), Orders=("order","nunique"))
        t["Margin"] = t.Profit/t.Sales
        st.dataframe(t.style.format({"Sales":"${:,.2f}", "Profit":"${:,.2f}", "Refunds":"${:,.2f}", "Margin":"{:.1%}"}), width="stretch")
st.divider()
st.subheader("First-order contribution")
st.caption("All categories • Fixed demand and returns • $7 fulfillment per buyer • Excludes overhead and repeat sales")
first = data[data["first"]]
buyers = first.customer.nunique()
left,right = st.columns(2)
pct = left.slider("Uniform discount (%)",0,40,15)
cac = right.slider("Customer acquisition cost ($)",0,70,25)
limit = ((first.list_sales*(1-first.returned/first.qty)).sum()*(1-pct/100)-first.cogs.sum())/buyers-7
left.metric("Contribution per new buyer", f"${limit-cac:.2f}")
right.metric("Break-even acquisition cost", f"${limit:.2f}")
st.download_button("Download full-year memo (PDF)", (root/"memo.pdf").read_bytes(), "memo.pdf", "application/pdf")
