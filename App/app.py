
import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)

# --------------------------------------------------
# 2. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "processed"

# --------------------------------------------------
# 3. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    orders_analysis = pd.read_csv(
        DATA_DIR / "orders_analysis.csv",
        parse_dates=["created_at"]
    )

    analysis_orders = pd.read_csv(
        DATA_DIR / "analysis_orders.csv",
        parse_dates=["created_at"]
    )

    experiment_assignment = pd.read_csv(
        DATA_DIR / "experiment_assignment.csv"
    )

    return orders_analysis, analysis_orders, experiment_assignment


try:
    orders_analysis, analysis_orders, experiment_assignment = load_data()

except Exception as error:
    st.error(f"Unable to load dashboard datasets: {error}")
    st.stop()

# --------------------------------------------------
# 4. DASHBOARD HEADER
# --------------------------------------------------

st.title("🌙 Zippto Night Owl")
st.subheader("Midnight Delivery Business Performance")

st.caption(
    "Business performance analysis | 4 Cities | "
    "Midnight–4 AM Delivery"
)

st.divider()

# --------------------------------------------------
# 5. DATASET STATUS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Cleaned Order Records", f"{len(orders_analysis):,}")

col2.metric("Delivered Analysis Records", f"{len(analysis_orders):,}")

col3.metric(
    "Experiment Customers",
    f"{experiment_assignment['customer_id'].nunique():,}"
)

st.success("All dashboard datasets loaded successfully.")


# COMPLETE DATASET COLUMN INSPECTION

st.header("Dataset Column Information")

datasets = {
    "Orders Analysis": orders_analysis,
    "Delivered Analysis": analysis_orders,
    "Experiment Assignment": experiment_assignment
}

for name, df in datasets.items():

    with st.expander(name):

        st.write("Shape:", df.shape)

        st.write("Complete column names:")

        for column in df.columns:
            st.write(f"- {column}")

        st.write("Data types:")
        st.dataframe(
            df.dtypes.astype(str).rename("Data Type"),
            use_container_width=True
        )
st.success("All dashboard datasets loaded successfully.")


# --------------------------------------------------
# 7. EXECUTIVE OVERVIEW
# --------------------------------------------------

st.divider()

st.header("📊 Executive Overview")

st.caption(
    "Business performance since the midnight delivery launch "
    "| 28 September 2026 onwards"
)

# Separate night and day orders
night_orders = analysis_orders[
    analysis_orders["time_period"] == "Night"
].copy()

day_orders = analysis_orders[
    analysis_orders["time_period"] == "Day"
].copy()

# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_orders = len(analysis_orders)

night_order_count = len(night_orders)

day_order_count = len(day_orders)

night_share = (
    night_order_count / total_orders * 100
    if total_orders else 0
)

# Average order value
night_aov = (
    night_orders["gmv"].sum() / night_order_count
    if night_order_count else 0
)

day_aov = (
    day_orders["gmv"].sum() / day_order_count
    if day_order_count else 0
)

# On-time delivery percentage
night_on_time = (
    night_orders["on_time"].astype(str).str.lower().eq("true").mean() * 100
    if night_order_count else 0
)

day_on_time = (
    day_orders["on_time"].astype(str).str.lower().eq("true").mean() * 100
    if day_order_count else 0
)

# Night repeat customer rate
night_customer_orders = (
    night_orders.groupby("customer_id")["order_id"].nunique()
)

total_night_customers = len(night_customer_orders)

repeat_night_customers = (
    night_customer_orders >= 2
).sum()

night_repeat_rate = (
    repeat_night_customers / total_night_customers * 100
    if total_night_customers else 0
)

# --------------------------------------------------
# DISPLAY KPI CARDS
# --------------------------------------------------

st.subheader("Order Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Delivered Orders",
    f"{total_orders:,}"
)

col2.metric(
    "Night Orders",
    f"{night_order_count:,}"
)

col3.metric(
    "Day Orders",
    f"{day_order_count:,}"
)

col4.metric(
    "Night Order Share",
    f"{night_share:.2f}%"
)

st.divider()

st.subheader("Customer Spending & Delivery")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Night AOV",
    f"₹{night_aov:,.2f}"
)

col2.metric(
    "Day AOV",
    f"₹{day_aov:,.2f}"
)

col3.metric(
    "Night On-Time Delivery",
    f"{night_on_time:.2f}%"
)

col4.metric(
    "Day On-Time Delivery",
    f"{day_on_time:.2f}%"
)

st.divider()

st.subheader("Customer Retention")

col1, col2 = st.columns(2)

col1.metric(
    "Night Customers",
    f"{total_night_customers:,}"
)

col2.metric(
    "Night Repeat Customer Rate",
    f"{night_repeat_rate:.2f}%"
)

# --------------------------------------------------
# KPI DEFINITIONS
# --------------------------------------------------

with st.expander("How are these KPIs calculated?"):

    st.markdown("""
    - **Total Delivered Orders:** Number of delivered orders
      since the launch date.
    - **Night Orders:** Delivered orders placed between
      12:00 AM and 3:59 AM IST.
    - **Night Order Share:** Night orders divided by
      all delivered orders.
    - **AOV:** Total GMV divided by delivered orders.
    - **On-Time Delivery:** Percentage of delivered orders
      completed within the promised delivery time.
    - **Night Repeat Customer Rate:** Customers with at least
      two night orders divided by all night customers.
    """)


# --------------------------------------------------
# 8. CITY PERFORMANCE ANALYSIS
# --------------------------------------------------

st.divider()

st.header("🏙️ City Performance")

st.caption(
    "Comparison of delivered orders and gross merchandise "
    "value across the four cities since launch."
)

# Calculate city-level performance
city_summary = (
    analysis_orders
    .groupby("city")
    .agg(
        delivered_orders=("order_id", "nunique"),
        gross_gmv=("gmv", "sum"),
        unique_customers=("customer_id", "nunique")
    )
    .reset_index()
)

# Calculate AOV
city_summary["aov"] = (
    city_summary["gross_gmv"] /
    city_summary["delivered_orders"]
)

# Sort cities by GMV
city_summary = city_summary.sort_values(
    "gross_gmv",
    ascending=False
)

# --------------------------------------------------
# CITY PERFORMANCE METRICS
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Highest Order Volume",
        city_summary.iloc[
            city_summary["delivered_orders"].argmax()
        ]["city"]
    )

with col2:
    st.metric(
        "Highest Gross GMV",
        city_summary.iloc[0]["city"]
    )


# --------------------------------------------------
# INTERACTIVE CITY CHART — MATPLOTLIB
# --------------------------------------------------

import matplotlib.pyplot as plt

st.subheader("City Comparison")

chart_metric = st.radio(
    "Select performance metric:",
    ["Delivered Orders", "Gross GMV"],
    horizontal=True
)

fig, ax = plt.subplots(figsize=(10, 5))

if chart_metric == "Delivered Orders":

    ax.bar(
        city_summary["city"],
        city_summary["delivered_orders"]
    )

    ax.set_ylabel("Number of Orders")
    ax.set_title("Delivered Orders by City")

    for i, value in enumerate(city_summary["delivered_orders"]):
        ax.text(i, value, f"{value:,}", ha="center", va="bottom")

else:

    ax.bar(
        city_summary["city"],
        city_summary["gross_gmv"]
    )

    ax.set_ylabel("Gross GMV (INR)")
    ax.set_title("Gross GMV by City")

    for i, value in enumerate(city_summary["gross_gmv"]):
        ax.text(i, value, f"₹{value/100000:.1f}L",
                ha="center", va="bottom")

ax.set_xlabel("City")
ax.tick_params(axis="x", rotation=15)
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)


# --------------------------------------------------
# 9. NIGHT VS DAY PERFORMANCE
# --------------------------------------------------

st.divider()
st.header("🌙 Night vs Day Performance")

st.caption(
    "Comparison of customer spending, delivery reliability "
    "and refund rates."
)

# Prepare order groups
night_orders = analysis_orders[
    analysis_orders["time_period"] == "Night"
].copy()

day_orders = analysis_orders[
    analysis_orders["time_period"] == "Day"
].copy()

# AOV
night_aov = night_orders["gmv"].mean()
day_aov = day_orders["gmv"].mean()

# On-time delivery
night_on_time = (
    night_orders["on_time"].astype(str).str.lower().eq("true").mean() * 100
)

day_on_time = (
    day_orders["on_time"].astype(str).str.lower().eq("true").mean() * 100
)

# Refunds linked to original delivered orders
refund_rows = orders_analysis[
    orders_analysis["status"] == "REFUNDED"
].copy()

refund_rows["original_order_id"] = (
    refund_rows["order_id"].astype(str).str.replace(
        r"-R$", "", regex=True
    )
)

original_orders = analysis_orders[
    ["order_id", "time_period", "gmv"]
].copy()

refund_analysis = refund_rows.merge(
    original_orders,
    left_on="original_order_id",
    right_on="order_id",
    how="inner"
)

refund_summary = (
    refund_analysis.groupby("time_period")
    .agg(refund_gmv=("gmv_x", "sum"))
)

gmv_summary = (
    analysis_orders.groupby("time_period")
    .agg(total_gmv=("gmv", "sum"))
)

refund_summary = refund_summary.join(gmv_summary)

refund_summary["refund_rate"] = (
    refund_summary["refund_gmv"].abs()
    / refund_summary["total_gmv"] * 100
)

night_refund_rate = refund_summary.loc["Night", "refund_rate"]
day_refund_rate = refund_summary.loc["Day", "refund_rate"]

# --------------------------------------------------
# DISPLAY COMPARISON
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("Average Order Value")

    st.metric("Night AOV", f"₹{night_aov:,.2f}")
    st.metric("Day AOV", f"₹{day_aov:,.2f}")

with col2:
    st.subheader("On-Time Delivery")

    st.metric("Night", f"{night_on_time:.2f}%")
    st.metric("Day", f"{day_on_time:.2f}%")

# --------------------------------------------------
# REFUND RATE
# --------------------------------------------------

st.subheader("Refund Rate Comparison")

col1, col2 = st.columns(2)

col1.metric("Night Refund Rate", f"{night_refund_rate:.2f}%")
col2.metric("Day Refund Rate", f"{day_refund_rate:.2f}%")

# --------------------------------------------------
# VISUAL COMPARISON
# --------------------------------------------------

import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

metrics = [
    ("Average Order Value", night_aov, day_aov, "₹"),
    ("On-Time Delivery", night_on_time, day_on_time, "%"),
    ("Refund Rate", night_refund_rate, day_refund_rate, "%")
]

for ax, (title, night_value, day_value, unit) in zip(axes, metrics):

    bars = ax.bar(
        ["Night", "Day"],
        [night_value, day_value]
    )

    ax.set_title(title)

    for bar, value in zip(bars, [night_value, day_value]):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{unit}{value:.2f}",
            ha="center",
            va="bottom"
        )

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# --------------------------------------------------
# BUSINESS INTERPRETATION
# --------------------------------------------------

st.subheader("Business Observations")

st.markdown(f"""
- Night AOV is ₹{night_aov:,.2f}, compared with ₹{day_aov:,.2f} during daytime.
- Night on-time delivery is {night_on_time:.2f}%, compared with {day_on_time:.2f}% during daytime.
- Night refund rate is {night_refund_rate:.2f}%, compared with {day_refund_rate:.2f}% during daytime.
""")

# --------------------------------------------------
# --------------------------------------------------
# 10. CONTRIBUTION MARGIN & UNIT ECONOMICS
# --------------------------------------------------

import json
import re
from scipy import stats
import numpy as np
import matplotlib.pyplot as plt

st.divider()
st.header("💰 Contribution Margin & Unit Economics")
st.caption("Financial performance since 28 September 2026.")

COST_FILE = PROJECT_ROOT / "data" / "raw" / "cost_sheet.json"
RIDER_FILE = PROJECT_ROOT / "data" / "raw" / "cost_rider_by_hour.csv"
STORE_FILE = PROJECT_ROOT / "data" / "raw" / "stores.csv"

try:
    with open(COST_FILE, "r", encoding="utf-8") as file:
        cost_config = json.load(file)
    rider_costs = pd.read_csv(RIDER_FILE)
    stores = pd.read_csv(STORE_FILE)
except Exception as error:
    st.error(f"Unable to load cost inputs: {error}")
    st.stop()

goods_margin = float(cost_config["gross_margin_on_goods"])
packaging_cost = float(cost_config["packaging_cost_per_order"])
night_store_cost = float(cost_config["night_store_cost_per_store_per_night_inr"])

# Identify rider schedule columns without relying on a fixed column spelling.
rider_costs.columns = rider_costs.columns.str.strip()
hour_column = next((c for c in rider_costs.columns if "hour" in c.lower()), None)
cost_column = next((c for c in rider_costs.columns if "cost" in c.lower() or "rate" in c.lower()), None)
if hour_column is None or cost_column is None:
    st.error(f"Could not identify hour/cost columns in rider schedule. Found: {list(rider_costs.columns)}")
    st.stop()

# Accept either one row per hour (e.g. 0, 1, 2) or hour ranges (e.g. 0-3).
rider_cost_map = {}
for _, row in rider_costs.iterrows():
    hour_value = str(row[hour_column]).strip()
    cost_value = pd.to_numeric(row[cost_column], errors="coerce")
    numbers = [int(value) for value in re.findall(r"\d+", hour_value)]
    if pd.isna(cost_value) or not numbers:
        continue
    if len(numbers) >= 2 and ("-" in hour_value or "to" in hour_value.lower()):
        start_hour, end_hour = numbers[0], numbers[1]
        for hour in range(start_hour, end_hour + 1):
            rider_cost_map[hour] = float(cost_value)
    else:
        rider_cost_map[numbers[0]] = float(cost_value)

profit_orders = analysis_orders.copy()
profit_orders["created_at_ist"] = pd.to_datetime(profit_orders["created_at_ist"], errors="coerce")
profit_orders["hour"] = profit_orders["created_at_ist"].dt.hour
profit_orders["rider_cost"] = profit_orders["hour"].map(rider_cost_map)
if profit_orders["rider_cost"].isna().any():
    missing_hours = sorted(profit_orders.loc[profit_orders["rider_cost"].isna(), "hour"].dropna().unique().tolist())
    st.error(f"Rider cost schedule does not cover these order hours: {missing_hours}")
    st.stop()

profit_orders["goods_revenue"] = goods_margin * (profit_orders["gmv"] - profit_orders["discount"])
profit_orders["net_revenue_before_refunds"] = profit_orders["goods_revenue"] + profit_orders["delivery_fee"]
profit_orders["packaging_cost"] = packaging_cost
profit_orders["variable_contribution"] = (
    profit_orders["net_revenue_before_refunds"]
    - profit_orders["rider_cost"]
    - profit_orders["packaging_cost"]
)

# Link each refund to its original delivered order so that the refund is
# attributed to the original order's city and day/night period.
refund_rows = orders_analysis.loc[orders_analysis["status"].eq("REFUNDED")].copy()
refund_rows["original_order_id"] = refund_rows["order_id"].astype(str).str.replace(r"-R$", "", regex=True)
original_order_lookup = profit_orders[["order_id", "time_period", "city", "customer_id"]].rename(
    columns={
        "order_id": "matched_order_id",
        "city": "original_city",
        "customer_id": "original_customer_id",
    }
)
refund_link = refund_rows.merge(
    original_order_lookup,
    left_on="original_order_id",
    right_on="matched_order_id",
    how="inner",
    validate="many_to_one",
)
refund_link["refund_adjustment"] = goods_margin * refund_link["gmv"]

refund_by_period = refund_link.groupby("time_period")["refund_adjustment"].sum()
summary = profit_orders.groupby("time_period").agg(
    orders=("order_id", "nunique"),
    gmv=("gmv", "sum"),
    revenue_before_refunds=("net_revenue_before_refunds", "sum"),
    rider_cost=("rider_cost", "sum"),
    packaging_cost=("packaging_cost", "sum"),
    variable_contribution=("variable_contribution", "sum"),
)
summary["refund_adjustment"] = refund_by_period.reindex(summary.index).fillna(0)
summary["net_revenue"] = summary["revenue_before_refunds"] + summary["refund_adjustment"]
summary["contribution_before_store_cost"] = summary["variable_contribution"] + summary["refund_adjustment"]

# The case specifies 16 night-enabled stores and 56 calendar nights.
# Use the store master flag if it exists; otherwise use the stated case count.
store_flag_col = next((c for c in stores.columns if "night" in c.lower() and ("enable" in c.lower() or "active" in c.lower())), None)
city_col_stores = next((c for c in stores.columns if c.lower() == "city"), None)
if store_flag_col:
    enabled_values = stores[store_flag_col].astype(str).str.strip().str.lower().isin(["true", "1", "yes", "y"])
    night_enabled_stores = stores.loc[enabled_values].copy()
    night_store_count = night_enabled_stores["store_id"].nunique()
else:
    night_enabled_stores = pd.DataFrame()
    night_store_count = 16  # fixed by the project case assumptions

launch_date = pd.Timestamp("2026-09-28")
last_order_date = pd.to_datetime(profit_orders["created_at_ist"], errors="coerce").max().normalize().tz_localize(None)
launch_nights = max(1, (last_order_date - launch_date).days + 1)
total_night_store_cost = night_store_count * launch_nights * night_store_cost
summary["night_store_cost"] = 0.0
if "Night" in summary.index:
    summary.loc["Night", "night_store_cost"] = total_night_store_cost
summary["contribution_after_store_cost"] = summary["contribution_before_store_cost"] - summary["night_store_cost"]
summary["contribution_per_order"] = summary["contribution_after_store_cost"] / summary["orders"]

st.subheader("Night vs Day Financial Performance")
financial_display = summary.reset_index().rename(columns={
    "time_period": "Period",
    "orders": "Delivered Orders",
    "gmv": "Gross GMV (₹)",
    "revenue_before_refunds": "Revenue Before Refunds (₹)",
    "rider_cost": "Rider Cost (₹)",
    "packaging_cost": "Packaging Cost (₹)",
    "refund_adjustment": "Refund Adjustment (₹)",
    "net_revenue": "Net Revenue (₹)",
    "night_store_cost": "Night Store Cost (₹)",
    "contribution_after_store_cost": "Contribution After Store Cost (₹)",
    "contribution_per_order": "Contribution per Order (₹)",
})
financial_currency_cols = [c for c in financial_display.columns if "(₹)" in c]
financial_format = {c: "₹{:,.2f}" for c in financial_currency_cols}
financial_format["Delivered Orders"] = "{:,.0f}"
st.dataframe(financial_display.style.format(financial_format), hide_index=True, use_container_width=True)

if "Night" in summary.index:
    night_cm = summary.loc["Night", "contribution_after_store_cost"]
    night_cm_per_order = summary.loc["Night", "contribution_per_order"]
    k1, k2 = st.columns(2)
    k1.metric("Night Contribution", f"₹{night_cm:,.2f}")
    k2.metric("Night Contribution per Order", f"₹{night_cm_per_order:,.2f}")

# City-level night economics. Allocate fixed cost to each city using its
# night-enabled store count; with this case's equal four-store allocation,
# each city receives one quarter of the total fixed night-store cost.
night_city_orders = profit_orders.loc[profit_orders["time_period"].eq("Night")].copy()
night_city_summary = night_city_orders.groupby("city").agg(
    orders=("order_id", "nunique"),
    variable_contribution=("variable_contribution", "sum"),
)
night_city_refunds = refund_link.loc[refund_link["time_period"].eq("Night")].groupby("original_city")["refund_adjustment"].sum()
night_city_summary["refund_adjustment"] = night_city_refunds.reindex(night_city_summary.index).fillna(0)

if store_flag_col and city_col_stores and not night_enabled_stores.empty:
    enabled_by_city = night_enabled_stores.groupby(city_col_stores)["store_id"].nunique()
    city_store_cost = enabled_by_city * launch_nights * night_store_cost
    night_city_summary["fixed_store_cost"] = city_store_cost.reindex(night_city_summary.index).fillna(0)
else:
    # The case states four night-enabled stores in each of the four cities.
    night_city_summary["fixed_store_cost"] = (4 * launch_nights * night_store_cost)

night_city_summary["contribution"] = (
    night_city_summary["variable_contribution"]
    + night_city_summary["refund_adjustment"]
    - night_city_summary["fixed_store_cost"]
)
night_city_summary["contribution_per_order"] = night_city_summary["contribution"] / night_city_summary["orders"]
night_city_summary = night_city_summary.sort_values("contribution_per_order")
st.subheader("Night Contribution by City")
st.dataframe(
    night_city_summary.reset_index().style.format({
        "variable_contribution": "₹{:,.2f}",
        "refund_adjustment": "₹{:,.2f}",
        "fixed_store_cost": "₹{:,.2f}",
        "contribution": "₹{:,.2f}",
        "contribution_per_order": "₹{:,.2f}",
        "orders": "{:,.0f}",
    }),
    hide_index=True,
    use_container_width=True,
)
if not night_city_summary.empty:
    worst_city = night_city_summary.index[0]
    st.warning(
        f"Lowest night contribution per order: {worst_city} "
        f"(₹{night_city_summary.loc[worst_city, 'contribution_per_order']:,.2f})."
    )
st.caption(
    f"Night store cost uses {night_store_count} enabled stores × {launch_nights} calendar nights × "
    f"₹{night_store_cost:,.0f} per store-night. Store-nights with zero orders are included. "
    "Contribution is an allocated operating measure, not total company profit."
)

# --------------------------------------------------
# 11. FREE-DELIVERY EXPERIMENT ANALYSIS
# --------------------------------------------------

st.divider()
st.header("🧪 Free-Delivery Experiment")
st.caption("Intent-to-treat comparison: customers are analysed in the group to which they were assigned.")

# Build one row per assigned customer, retaining customers with zero orders.
experiment_data = experiment_assignment[["customer_id", "experiment_group"]].drop_duplicates("customer_id").copy()
assigned_ids = set(experiment_data["customer_id"])
night_experiment_orders = profit_orders.loc[
    profit_orders["time_period"].eq("Night") & profit_orders["customer_id"].isin(assigned_ids)
].copy()

customer_orders = night_experiment_orders.groupby("customer_id").agg(
    night_orders=("order_id", "nunique"),
    customer_gmv=("gmv", "sum"),
).reset_index()
customer_contribution = night_experiment_orders.groupby("customer_id")["variable_contribution"].sum().reset_index()

# Refund adjustments are assigned to the original night order's customer.
experiment_refunds = refund_link.loc[refund_link["time_period"].eq("Night")].copy()
customer_refunds = experiment_refunds.groupby("original_customer_id")["refund_adjustment"].sum().rename_axis("customer_id").reset_index()

experiment_data = (
    experiment_data
    .merge(customer_orders, on="customer_id", how="left", validate="one_to_one")
    .merge(customer_contribution, on="customer_id", how="left", validate="one_to_one")
    .merge(customer_refunds, on="customer_id", how="left", validate="one_to_one")
)
experiment_data = experiment_data.fillna({
    "night_orders": 0,
    "customer_gmv": 0,
    "variable_contribution": 0,
    "refund_adjustment": 0,
})
experiment_data["final_variable_contribution"] = (
    experiment_data["variable_contribution"] + experiment_data["refund_adjustment"]
)

# Group-level results
experiment_summary = experiment_data.groupby("experiment_group").agg(
    assigned_customers=("customer_id", "nunique"),
    total_night_orders=("night_orders", "sum"),
    customers_ordering=("night_orders", lambda values: int((values > 0).sum())),
    total_gmv=("customer_gmv", "sum"),
    total_contribution=("final_variable_contribution", "sum"),
)
experiment_summary["orders_per_customer"] = experiment_summary["total_night_orders"] / experiment_summary["assigned_customers"]
experiment_summary["conversion_rate"] = experiment_summary["customers_ordering"] / experiment_summary["assigned_customers"] * 100
experiment_summary["aov"] = experiment_summary["total_gmv"] / experiment_summary["total_night_orders"].replace(0, np.nan)
experiment_summary["contribution_per_customer"] = experiment_summary["total_contribution"] / experiment_summary["assigned_customers"]

required_groups = {"control", "free_delivery"}
if not required_groups.issubset(set(experiment_summary.index)):
    st.error("Experiment assignment must contain both 'control' and 'free_delivery' groups.")
    st.stop()

control = experiment_data.loc[experiment_data["experiment_group"].eq("control")].copy()
treatment = experiment_data.loc[experiment_data["experiment_group"].eq("free_delivery")].copy()

# Frequency: Welch's two-sample t-test and Welch confidence interval.
control_frequency = control["night_orders"].to_numpy(dtype=float)
treatment_frequency = treatment["night_orders"].to_numpy(dtype=float)
frequency_test = stats.ttest_ind(treatment_frequency, control_frequency, equal_var=False)
frequency_difference = treatment_frequency.mean() - control_frequency.mean()
frequency_se = np.sqrt(
    treatment_frequency.var(ddof=1) / len(treatment_frequency)
    + control_frequency.var(ddof=1) / len(control_frequency)
)
frequency_df_num = (
    treatment_frequency.var(ddof=1) / len(treatment_frequency)
    + control_frequency.var(ddof=1) / len(control_frequency)
) ** 2
frequency_df_den = (
    (treatment_frequency.var(ddof=1) / len(treatment_frequency)) ** 2 / (len(treatment_frequency) - 1)
    + (control_frequency.var(ddof=1) / len(control_frequency)) ** 2 / (len(control_frequency) - 1)
)
frequency_df = frequency_df_num / frequency_df_den
frequency_critical = stats.t.ppf(0.975, frequency_df)
frequency_ci = (
    frequency_difference - frequency_critical * frequency_se,
    frequency_difference + frequency_critical * frequency_se,
)
frequency_lift = frequency_difference / control_frequency.mean() * 100 if control_frequency.mean() else np.nan

# Conversion: two-proportion z-test. Difference is treatment minus control.
control_converters = int((control["night_orders"] > 0).sum())
treatment_converters = int((treatment["night_orders"] > 0).sum())
control_n, treatment_n = len(control), len(treatment)
control_conversion = control_converters / control_n
treatment_conversion = treatment_converters / treatment_n
pooled_conversion = (control_converters + treatment_converters) / (control_n + treatment_n)
conversion_se_pooled = np.sqrt(pooled_conversion * (1 - pooled_conversion) * (1 / control_n + 1 / treatment_n))
conversion_z = (treatment_conversion - control_conversion) / conversion_se_pooled
conversion_p = 2 * stats.norm.sf(abs(conversion_z))
conversion_difference_pp = (treatment_conversion - control_conversion) * 100
# Unpooled normal-approximation CI for the conversion-rate difference.
conversion_se_unpooled = np.sqrt(
    treatment_conversion * (1 - treatment_conversion) / treatment_n
    + control_conversion * (1 - control_conversion) / control_n
)
conversion_ci = (
    conversion_difference_pp - 1.96 * conversion_se_unpooled * 100,
    conversion_difference_pp + 1.96 * conversion_se_unpooled * 100,
)

# Contribution: customer-level Welch test and Welch confidence interval.
control_contribution = control["final_variable_contribution"].to_numpy(dtype=float)
treatment_contribution = treatment["final_variable_contribution"].to_numpy(dtype=float)
contribution_test = stats.ttest_ind(treatment_contribution, control_contribution, equal_var=False)
contribution_difference = treatment_contribution.mean() - control_contribution.mean()
contribution_se = np.sqrt(
    treatment_contribution.var(ddof=1) / len(treatment_contribution)
    + control_contribution.var(ddof=1) / len(control_contribution)
)
contribution_df_num = contribution_se ** 4
contribution_df_den = (
    (treatment_contribution.var(ddof=1) / len(treatment_contribution)) ** 2 / (len(treatment_contribution) - 1)
    + (control_contribution.var(ddof=1) / len(control_contribution)) ** 2 / (len(control_contribution) - 1)
)
contribution_df = contribution_df_num / contribution_df_den
contribution_critical = stats.t.ppf(0.975, contribution_df)
contribution_ci = (
    contribution_difference - contribution_critical * contribution_se,
    contribution_difference + contribution_critical * contribution_se,
)

st.subheader("Control vs Free Delivery")
experiment_display = experiment_summary.reset_index().rename(columns={
    "experiment_group": "Experiment Group",
    "assigned_customers": "Assigned Customers",
    "total_night_orders": "Night Orders",
    "customers_ordering": "Customers Ordering",
    "total_gmv": "Total GMV (₹)",
    "total_contribution": "Total Variable Contribution (₹)",
    "orders_per_customer": "Orders per Customer",
    "conversion_rate": "Conversion Rate (%)",
    "aov": "AOV (₹)",
    "contribution_per_customer": "Contribution per Customer (₹)",
})
experiment_format = {
    "Assigned Customers": "{:,.0f}",
    "Night Orders": "{:,.0f}",
    "Customers Ordering": "{:,.0f}",
    "Total GMV (₹)": "₹{:,.2f}",
    "Total Variable Contribution (₹)": "₹{:,.2f}",
    "Orders per Customer": "{:.4f}",
    "Conversion Rate (%)": "{:.2f}%",
    "AOV (₹)": "₹{:,.2f}",
    "Contribution per Customer (₹)": "₹{:,.2f}",
}
st.dataframe(experiment_display.style.format(experiment_format), hide_index=True, use_container_width=True)

st.subheader("Experiment Impact")
c1, c2, c3 = st.columns(3)
c1.metric("Night Order Frequency Lift", f"{frequency_lift:+.2f}%")
c2.metric("Conversion Difference", f"{conversion_difference_pp:+.2f} pp")
c3.metric("Contribution Difference / Customer", f"₹{contribution_difference:,.2f}")

st.subheader("Statistical Significance and Confidence Intervals")
s1, s2, s3 = st.columns(3)
s1.markdown("**Night order frequency**")
s1.write(f"p-value: {frequency_test.pvalue:.4g}")
s1.write(f"95% CI: {frequency_ci[0]:.4f} to {frequency_ci[1]:.4f} orders/customer")
s2.markdown("**Conversion rate**")
s2.write(f"p-value: {conversion_p:.4g}")
s2.write(f"95% CI: {conversion_ci[0]:.2f} to {conversion_ci[1]:.2f} pp")
s3.markdown("**Variable contribution/customer**")
s3.write(f"p-value: {contribution_test.pvalue:.4g}")
s3.write(f"95% CI: ₹{contribution_ci[0]:,.2f} to ₹{contribution_ci[1]:,.2f}")

# Baseline balance and adjusted analysis. Previous behaviour is measured
# using delivered orders before the experiment launch date.
launch_ts = pd.Timestamp("2026-09-28", tz="Asia/Kolkata")
pre_orders = orders_analysis.loc[
    orders_analysis["status"].eq("DELIVERED")
    & (pd.to_datetime(orders_analysis["created_at_ist"], errors="coerce") < launch_ts)
].copy()
pre_activity = pre_orders.groupby("customer_id").agg(
    previous_orders=("order_id", "nunique"),
    previous_gmv=("gmv", "sum"),
).reset_index()

adjusted_data = experiment_assignment[["customer_id", "experiment_group"]].merge(
    pre_activity, on="customer_id", how="left", validate="one_to_one"
).merge(
    customer_orders[["customer_id", "night_orders"]], on="customer_id", how="left", validate="one_to_one"
)
adjusted_data = adjusted_data.fillna({"previous_orders": 0, "previous_gmv": 0, "night_orders": 0})
adjusted_data["treatment"] = adjusted_data["experiment_group"].eq("free_delivery").astype(int)
adjusted_data["previous_gmv_1000"] = adjusted_data["previous_gmv"] / 1000

# OLS with HC3 heteroskedasticity-robust standard errors; treatment
# coefficient is adjusted for pre-experiment order count and GMV.
y = adjusted_data["night_orders"].to_numpy(dtype=float)
X = np.column_stack([
    np.ones(len(adjusted_data)),
    adjusted_data["treatment"].to_numpy(dtype=float),
    adjusted_data["previous_orders"].to_numpy(dtype=float),
    adjusted_data["previous_gmv_1000"].to_numpy(dtype=float),
])
xtx_inverse = np.linalg.pinv(X.T @ X)
beta = xtx_inverse @ X.T @ y
residuals = y - X @ beta
leverage = np.clip(np.sum((X @ xtx_inverse) * X, axis=1), 0, 0.999999)
adjusted_residuals = residuals / (1 - leverage)
meat = X.T @ (X * (adjusted_residuals ** 2)[:, None])
covariance = xtx_inverse @ meat @ xtx_inverse
adjusted_se = np.sqrt(np.diag(covariance))
adjusted_effect = beta[1]
adjusted_t = adjusted_effect / adjusted_se[1]
adjusted_p = 2 * stats.t.sf(abs(adjusted_t), df=len(y) - X.shape[1])
adjusted_critical = stats.t.ppf(0.975, df=len(y) - X.shape[1])
adjusted_ci = (
    adjusted_effect - adjusted_critical * adjusted_se[1],
    adjusted_effect + adjusted_critical * adjusted_se[1],
)

baseline_summary = adjusted_data.groupby("experiment_group").agg(
    assigned_customers=("customer_id", "nunique"),
    previous_active_customers=("previous_orders", lambda values: int((values > 0).sum())),
    previous_orders_per_customer=("previous_orders", "mean"),
    previous_gmv_per_customer=("previous_gmv", "mean"),
)
baseline_summary["previous_active_rate_pct"] = (
    baseline_summary["previous_active_customers"] / baseline_summary["assigned_customers"] * 100
)
st.subheader("Pre-Experiment Group Balance")
st.caption("Checks whether the two assigned groups had similar customer activity before launch.")
st.dataframe(baseline_summary.reset_index().style.format({
    "assigned_customers": "{:,.0f}",
    "previous_active_customers": "{:,.0f}",
    "previous_orders_per_customer": "{:.3f}",
    "previous_gmv_per_customer": "₹{:,.2f}",
    "previous_active_rate_pct": "{:.2f}%",
}), hide_index=True, use_container_width=True)
st.subheader("Baseline-Adjusted Treatment Effect")
st.metric("Adjusted difference in night orders per assigned customer", f"{adjusted_effect:+.4f}")
st.write(f"HC3 robust p-value: {adjusted_p:.4g}")
st.write(f"95% CI: {adjusted_ci[0]:.4f} to {adjusted_ci[1]:.4f} orders/customer")
st.caption("OLS adjustment controls for each customer's pre-launch delivered-order count and GMV (per ₹1,000). This is an adjusted analysis, not a replacement for the randomized-group comparison.")

# Weekly treatment/control order-frequency trend, including customers with
# zero orders in each week. Holm adjustment controls family-wise error over
# the eight weekly comparisons.
experiment_start = pd.Timestamp("2026-09-28", tz="Asia/Kolkata")
weekly_orders = night_experiment_orders.copy()
weekly_orders["week_number"] = (
    (pd.to_datetime(weekly_orders["created_at_ist"], errors="coerce") - experiment_start).dt.days // 7
).astype("Int64")
weekly_orders = weekly_orders.loc[weekly_orders["week_number"].between(0, 7)].copy()
weekly_customer = weekly_orders.groupby(["customer_id", "week_number"]).size().rename("orders").reset_index()
customer_week_index = pd.MultiIndex.from_product(
    [experiment_data["customer_id"].tolist(), range(8)],
    names=["customer_id", "week_number"],
)
weekly_panel = (
    weekly_customer.set_index(["customer_id", "week_number"])
    .reindex(customer_week_index, fill_value=0)
    .reset_index()
    .merge(experiment_data[["customer_id", "experiment_group"]], on="customer_id", how="left", validate="many_to_one")
)
weekly_results = []
weekly_p_values = []
for week in range(8):
    wk = weekly_panel.loc[weekly_panel["week_number"].eq(week)]
    ctrl = wk.loc[wk["experiment_group"].eq("control"), "orders"].to_numpy(dtype=float)
    trt = wk.loc[wk["experiment_group"].eq("free_delivery"), "orders"].to_numpy(dtype=float)
    test = stats.ttest_ind(trt, ctrl, equal_var=False)
    control_mean = ctrl.mean()
    treatment_mean = trt.mean()
    lift = ((treatment_mean / control_mean) - 1) * 100 if control_mean else np.nan
    weekly_results.append({
        "Week": f"Week {week + 1}",
        "Control orders/customer": control_mean,
        "Free orders/customer": treatment_mean,
        "Frequency lift (%)": lift,
        "p-value": test.pvalue,
    })
    weekly_p_values.append(test.pvalue)

# Holm-Bonferroni adjusted p-values.
order = np.argsort(weekly_p_values)
adjusted_p_values = np.empty(len(weekly_p_values), dtype=float)
running_max = 0.0
m = len(weekly_p_values)
for rank, index in enumerate(order):
    candidate = (m - rank) * weekly_p_values[index]
    running_max = max(running_max, candidate)
    adjusted_p_values[index] = min(running_max, 1.0)
for i, result in enumerate(weekly_results):
    result["Holm-adjusted p-value"] = adjusted_p_values[i]
weekly_results_df = pd.DataFrame(weekly_results)
st.subheader("Weekly Experiment Trend")
st.dataframe(weekly_results_df.style.format({
    "Control orders/customer": "{:.4f}",
    "Free orders/customer": "{:.4f}",
    "Frequency lift (%)": "{:+.2f}%",
    "p-value": "{:.4g}",
    "Holm-adjusted p-value": "{:.4g}",
}), hide_index=True, use_container_width=True)

weekly_chart = weekly_results_df.set_index("Week")[["Control orders/customer", "Free orders/customer"]]
st.line_chart(weekly_chart, use_container_width=True)
st.caption("Weekly p-values are adjusted using the Holm method because eight weekly comparisons are being made. A non-significant later week does not by itself prove that novelty caused the effect to fade.")

# Charts for the headline experiment metrics.
st.subheader("Experiment Group Comparison")
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
chart_metrics = [
    ("Orders per Customer", "orders_per_customer"),
    ("Conversion Rate (%)", "conversion_rate"),
    ("Contribution per Customer (₹)", "contribution_per_customer"),
]
chart_groups = ["control", "free_delivery"]
chart_labels = ["Control", "Free Delivery"]
for ax, (chart_title, metric) in zip(axes, chart_metrics):
    values = [experiment_summary.loc[group, metric] for group in chart_groups]
    bars = ax.bar(chart_labels, values)
    ax.set_title(chart_title)
    ax.tick_params(axis="x", rotation=15)
    for bar, value in zip(bars, values):
        y_pos = bar.get_height()
        ax.annotate(f"{value:.2f}", (bar.get_x() + bar.get_width() / 2, y_pos),
                    xytext=(0, 4), textcoords="offset points", ha="center", va="bottom")
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Business readout: use computed values, not hard-coded numbers.
st.subheader("Experiment Conclusion")
conversion_significance = "statistically significant" if conversion_p < 0.05 else "not statistically significant"
frequency_significance = "statistically significant" if frequency_test.pvalue < 0.05 else "not statistically significant"
contribution_significance = "statistically significant" if contribution_test.pvalue < 0.05 else "not statistically significant"
st.markdown(f"""
- Free delivery changed night-order frequency by **{frequency_lift:+.2f}%**; this difference is **{frequency_significance}** (Welch test p = {frequency_test.pvalue:.3g}).
- Conversion changed by **{conversion_difference_pp:+.2f} percentage points**; this difference is **{conversion_significance}** (two-proportion test p = {conversion_p:.3g}).
- AOV was **₹{experiment_summary.loc['control', 'aov']:,.2f}** in control and **₹{experiment_summary.loc['free_delivery', 'aov']:,.2f}** with free delivery.
- Variable contribution changed by **₹{contribution_difference:,.2f} per assigned customer**; this difference is **{contribution_significance}** (Welch test p = {contribution_test.pvalue:.3g}).
- Baseline-adjusted treatment effect: **{adjusted_effect:+.4f} night orders per assigned customer** (95% CI {adjusted_ci[0]:.4f} to {adjusted_ci[1]:.4f}).
""")
st.warning(
    "Higher order frequency did not translate into higher variable contribution per assigned customer. "
    "The results do not support a blanket free-delivery rollout on profitability grounds. "
    "The weekly pattern is consistent with a declining effect, but it does not establish novelty as the cause."
)
