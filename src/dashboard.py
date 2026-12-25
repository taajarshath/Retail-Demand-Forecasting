import requests
import pandas as pd
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Retail Demand Forecasting",
    page_icon="📈",
    layout="wide"
)


def get_api(endpoint, params=None):
    try:
        response = requests.get(
            f"{API_URL}/{endpoint}",
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException:
        st.error("Unable to connect to the forecasting API.")
        st.stop()


st.title("Retail Demand Forecasting")
st.caption(
    "XGBoost | January - March 2018 | "
    "Historical forecasting demonstration"
)

summary = get_api("summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total forecast demand",
    f"{summary['total_forecast_demand']:,}"
)

c2.metric("Stores", summary["stores"])
c3.metric("Products", summary["products"])
c4.metric("Forecast days", summary["forecast_days"])

st.sidebar.header("Forecast Filters")

store = st.sidebar.selectbox(
    "Select Store",
    range(1, 11)
)

item = st.sidebar.selectbox(
    "Select Product",
    range(1, 51)
)

params = {
    "store": store,
    "item": item
}

result = get_api("forecast", params)
inventory = get_api("inventory", params)

df = pd.DataFrame(result["forecast"])
df["date"] = pd.to_datetime(df["date"])

st.divider()

overview, demand, planning = st.tabs(
    [
        "Business Overview",
        "Demand Forecast",
        "Inventory Planning"
    ]
)

with overview:

    st.subheader("Monthly Demand Forecast")

    monthly = pd.DataFrame(
        summary["monthly_demand"]
    )

    st.bar_chart(
        monthly.set_index("month")["forecast_demand"]
    )

    st.subheader("Model Evaluation")

    m1, m2, m3 = st.columns(3)

    m1.metric("Validation sMAPE", "11.04%")
    m2.metric("Holdout sMAPE", "12.41%")
    m3.metric("Baseline Error Reduction", "30.47%")

with demand:

    st.subheader(f"Store {store} — Product {item}")

    d1, d2, d3 = st.columns(3)

    d1.metric(
        "90-Day Demand",
        f"{result['total_demand']:,.0f}"
    )

    d2.metric(
        "Average Daily Demand",
        f"{df['predicted_sales'].mean():.2f}"
    )

    d3.metric(
        "Peak Daily Demand",
        f"{df['predicted_sales'].max():.2f}"
    )

    st.line_chart(
        df.set_index("date")["predicted_sales"]
    )

    st.dataframe(
        df.round(2),
        hide_index=True
    )

    st.download_button(
        "Download Forecast CSV",
        data=df.to_csv(index=False),
        file_name=f"store_{store}_item_{item}_forecast.csv",
        mime="text/csv"
    )

with planning:

    st.subheader("Inventory Recommendations")

    i1, i2, i3 = st.columns(3)

    i1.metric(
        "Safety Stock",
        int(inventory["safety_stock"])
    )

    i2.metric(
        "Reorder Point",
        int(inventory["reorder_point"])
    )

    i3.metric(
        "Target Inventory",
        int(inventory["target_inventory"])
    )

    st.write(
        "**Demand priority:**",
        inventory["demand_priority"]
    )

    st.info(inventory["recommendation"])

    st.caption(
        "Illustrative estimates at January 1, 2018. "
        "7-day lead time, 7-day review cycle, "
        "nominal 95% service level."
    )

    if st.checkbox("Calculate replenishment quantity"):

        current_stock = st.number_input(
            "Current stock units",
            min_value=0,
            step=1
        )

        incoming_stock = st.number_input(
            "Incoming stock units",
            min_value=0,
            step=1
        )

        backorders = st.number_input(
            "Backorder units",
            min_value=0,
            step=1
        )

        position = (
            current_stock +
            incoming_stock -
            backorders
        )

        order_quantity = max(
            0,
            int(inventory["target_inventory"]) - position
        )

        st.metric(
            "Estimated Replenishment Quantity",
            order_quantity
        )

        st.caption(
            "Assumes incoming stock arrives as planned."
        )

st.divider()

st.caption(
    "Retail Demand Forecasting | "
    "Portfolio Project by Taaj Arshath"
)