# Retail revenue and profitability analysis

**[Open the live Streamlit dashboard](https://parv-retail-revenue-analysis.streamlit.app/)** · [Read the decision memo (PDF)](memo.pdf)

Which product categories generate the most gross profit, and how much can the business afford to spend acquiring a new customer? This dashboard explores both questions using 10,000 cleaned order lines from a simulated retailer in 2025. All amounts are in USD.

## Dashboard preview

| Sales overview | Monthly trends | First-order contribution |
| :---: | :---: | :---: |
| [![Net sales, gross profit, margin and average order value](overview.jpg)](https://parv-retail-revenue-analysis.streamlit.app/) | [![Monthly net sales and gross profit for 2025](monthly.jpg)](https://parv-retail-revenue-analysis.streamlit.app/) | [![Discount and acquisition cost sliders showing $17.54 contribution](contribution.jpg)](https://parv-retail-revenue-analysis.streamlit.app/) |

## Full-year performance

| Net sales | Gross profit | Gross margin | Average order value |
| ---: | ---: | ---: | ---: |
| $749,773.25 | $333,255.25 | 44.4% | $124.96 |

## What the data suggests

- **Home generated the most gross profit** at $124,922 on $270,262 in net sales. Beauty had the highest gross margin at 62.7%, but its smaller sales volume limited gross profit to $56,862.
- **Apparel accounted for 32.4% of net sales and 62.9% of refunds.** The memo proposes testing a 20% discount cap in Apparel. A controlled test would show whether higher profit per item offsets any decline in purchases.

## Explore the dashboard

1. Select **Apparel** to compare monthly net sales and gross profit. Clear the filter to return to the full business.
2. Open **Customer cohorts** to compare buyers grouped by the month of their first observed purchase. Earlier cohorts have more time to accumulate sales, so full-year totals alone cannot establish retention.
3. Set the discount to **15%** and customer acquisition cost (CAC) to **$25**. The model estimates **$17.54** in first-order contribution per new buyer. At **$42.54** CAC, that contribution falls to approximately zero.

## How the metrics work

| Metric | Calculation |
| --- | --- |
| Net sales | List sales less discounts and refunds at the price paid |
| Gross profit | Net sales less product cost for items kept |
| Gross margin | Total gross profit divided by total net sales |
| Average order value | Net sales divided by distinct orders, including fully returned orders |
| First-order contribution | Discounted value of items kept on the first order less product cost, $7 fulfillment and CAC, per new buyer |

Refunds are assigned to the original sale month. An order can include multiple categories, so category order counts overlap. The contribution calculator always uses all categories and holds demand and returns constant. It excludes overhead and repeat purchases.

## Run locally

Use Python 3.12 and Git. In a terminal, run the following commands on macOS or Linux.

```bash
git clone https://github.com/parvagrawal-crypto/retail-revenue-analysis.git
cd retail-revenue-analysis
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Open the local URL printed by Streamlit. The app reads [clean.csv](clean.csv) directly. No database or API keys are required.

## Repository files

| File | Purpose |
| --- | --- |
| [streamlit_app.py](streamlit_app.py) | Streamlit interface, pandas calculations and scenario model |
| [clean.csv](clean.csv) | Simulated order lines used by the dashboard |
| [memo.pdf](memo.pdf) | Business recommendation and proposed pricing experiment |
| [requirements.txt](requirements.txt) | Python dependencies |
