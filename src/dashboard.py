import streamlit as st
import pandas as pd
import plotly.express as px

# ------------- PAGE CONFIG -------------
st.set_page_config(
    page_title="The Data Weaver - Weather vs Food Orders",
    page_icon="🧵",
    layout="wide",
)

st.title("🧵 The Data Weaver")
st.caption("How does weather change what we order?")

st.write("---")

# ------------- LOAD & PREPARE DATA -------------
weather = pd.read_csv("data/weather.csv")
orders = pd.read_csv("data/orders.csv")

# convert dates
weather["date"] = pd.to_datetime(weather["date"])
orders["date"] = pd.to_datetime(orders["date"])

# merge so each order row has weather info
merged = pd.merge(orders, weather, on="date")

# ------------- SIDEBAR FILTERS -------------
st.sidebar.title("🎛 Controls")

# weather filter
weather_types = merged["weather"].unique().tolist()
selected_weather = st.sidebar.multiselect(
    "Weather type:",
    options=weather_types,
    default=weather_types,
)

# if user clears all, use all again
if not selected_weather:
    selected_weather = weather_types

# date range filter
min_date = merged["date"].min().date()
max_date = merged["date"].max().date()

date_range = st.sidebar.date_input(
    "Date range:",
    value=[min_date, max_date],
    min_value=min_date,
    max_value=max_date,
)

# ------------- APPLY FILTERS -------------
filtered = merged.copy()
filtered = filtered[filtered["weather"].isin(selected_weather)]

if isinstance(date_range, (list, tuple)):
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

filtered = filtered[
    (filtered["date"] >= pd.to_datetime(start_date))
    & (filtered["date"] <= pd.to_datetime(end_date))
]

# ------------- METRIC CARDS -------------
st.subheader("📌 Overview (for selected filters)")

total_orders = int(filtered["orders"].sum())
rainy_orders = int(filtered[filtered["weather"] == "Rainy"]["orders"].sum())
sunny_orders = int(filtered[filtered["weather"] == "Sunny"]["orders"].sum())

col1, col2, col3 = st.columns(3)
col1.metric("🍽 Total Orders", total_orders)
col2.metric("🌧 Orders on Rainy Days", rainy_orders)
col3.metric("☀ Orders on Sunny Days", sunny_orders)

st.write("---")

# ------------- RAW DATA (OPTIONAL) -------------
with st.expander("📄 View filtered raw data"):
    st.dataframe(filtered)

# ------------- LINE CHART: ORDERS vs TEMP -------------
st.subheader("📈 Orders vs Max Temperature")

daily_summary = (
    filtered.groupby("date", as_index=False)
    .agg({"orders": "sum", "max_temp": "mean"})
)

if not daily_summary.empty:
    line_fig = px.line(
        daily_summary,
        x="date",
        y=["orders", "max_temp"],
        title="Orders vs Max Temperature",
        markers=True,
        color_discrete_sequence=["#EF4444", "#3B82F6"],  # red & blue
    )
    line_fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Value",
        legend_title="Metric",
    )
    st.plotly_chart(line_fig, use_container_width=True)
else:
    st.info("No data available for the selected filters.")

# ------------- BAR CHART: TOTAL ORDERS BY WEATHER -------------
st.subheader("🌤 Total Orders by Weather Type")

weather_summary = (
    filtered.groupby("weather")["orders"]
    .sum()
    .reset_index()
    .sort_values("orders", ascending=False)
)

if not weather_summary.empty:
    bar_fig = px.bar(
        weather_summary,
        x="weather",
        y="orders",
        title="Total Orders by Weather",
        color="weather",
        color_discrete_map={
            "Sunny": "#FACC15",   # yellow
            "Rainy": "#3B82F6",   # blue
            "Cloudy": "#9CA3AF",  # gray
        },
    )
    bar_fig.update_layout(
        xaxis_title="Weather",
        yaxis_title="Total Orders",
        showlegend=False,
    )
    st.plotly_chart(bar_fig, use_container_width=True)
else:
    st.info("No weather summary for the selected filters.")

# ------------- BAR CHART: CUISINE vs WEATHER -------------
st.subheader("🍲 Cuisine Popularity by Weather")

cuisine_weather = (
    filtered.groupby(["cuisine", "weather"], as_index=False)["orders"].sum()
)

if not cuisine_weather.empty:
    cuisine_fig = px.bar(
        cuisine_weather,
        x="cuisine",
        y="orders",
        color="weather",
        barmode="group",
        title="Cuisine Popularity by Weather",
        color_discrete_map={
            "Sunny": "#FACC15",
            "Rainy": "#3B82F6",
            "Cloudy": "#9CA3AF",
        },
    )
    cuisine_fig.update_layout(
        xaxis_title="Cuisine",
        yaxis_title="Total Orders",
    )
    st.plotly_chart(cuisine_fig, use_container_width=True)
else:
    st.info("No cuisine data for the selected filters.")