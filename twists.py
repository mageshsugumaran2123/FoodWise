
import streamlit as st
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor


# Train model and calculate illustrative demand range
def forecast(data, day, food, uncertainty=1.0):

    data = data.copy()

    if data.empty:
        return None

    X = pd.get_dummies(
        data[["Day", "Food"]],
        dtype=int
    )

    y = data["Sold"]

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=5,
        random_state=42
    )

    model.fit(X, y)

    sample = pd.DataFrame({
        "Day": [day],
        "Food": [food]
    })

    sample = pd.get_dummies(
        sample, dtype=int
    ).reindex(columns=X.columns, fill_value=0)

    if day not in data["Day"].values:
        return None

    if food not in data["Food"].values:
        return None

    prediction = float(model.predict(sample)[0])

    # Historical residual variation
    errors = np.abs(y - model.predict(X))

    margin = max(
        5,
        float(np.percentile(errors, 90))
    ) * uncertainty

    return (
        round(prediction),
        max(0, int(np.floor(prediction - margin))),
        int(np.ceil(prediction + margin))
    )


def show_twists(df):

    st.header("Unexpected Demand Challenges")

    twist = st.selectbox(
        "Select Judge Challenge",
        [
            "13.1 Demand Reverses",
            "13.2 Missing Historical Data",
            "13.3 Competing Menu Choices",
            "13.4 Budget Restriction",
            "13.5 Stockout Days"
        ]
    )

    # TWIST 13.1
    if twist == "13.1 Demand Reverses":

        st.subheader("Sudden Event Cancellation")

        original = st.number_input(
            "Original Forecast", 0, 10000, 100
        )

        prepared = st.number_input(
            "Already Prepared Meals", 0, 10000, 60
        )

        revised = st.number_input(
            "Revised Demand", 0, 10000, 40
        )

        surplus = max(0, prepared - revised)
        additional = max(0, revised - prepared)

        c1, c2, c3 = st.columns(3)

        c1.metric("Committed Stock", prepared)
        c2.metric("Projected Surplus", surplus)
        c3.metric("Revised Production", additional)

        st.metric(
            "Demand Change",
            revised,
            delta=revised-original
        )

        if additional == 0:
            st.warning("Stop further cooking.")
        else:
            st.success(
                f"Prepare {additional} more meals."
            )

        if surplus > 0:
            st.info(
                "Handle surplus according to "
                "food safety requirements."
            )

    # TWIST 13.2
    elif twist == "13.2 Missing Historical Data":

        st.subheader("Forecast Under Missing Data")

        day = st.selectbox(
            "Day", sorted(df["Day"].unique())
        )

        food = st.selectbox(
            "Food", sorted(df["Food"].unique())
        )

        dates = sorted(df["Date"].unique())

        missing = st.multiselect(
            "Remove Historical Dates",
            dates,
            max_selections=3
        )

        reduced = df[
            ~df["Date"].isin(missing)
        ]

        full = forecast(df, day, food)

        # Conservative uncertainty expansion
        factor = 1 + 0.25 * len(missing)

        updated = forecast(
            reduced, day, food, factor
        )

        if full is None or updated is None:
            st.error("Insufficient historical data.")
            return

        c1, c2 = st.columns(2)

        c1.metric(
            "Complete Data Forecast", full[0]
        )

        c1.write(
            f"Range: {full[1]} - {full[2]}"
        )

        c2.metric(
            "Reduced Data Forecast", updated[0]
        )

        c2.write(
            f"Range: {updated[1]} - {updated[2]}"
        )

        st.success(
            f"Conservative initial preparation: "
            f"{updated[1]} portions."
        )

        st.write("Removed dates:", len(missing))
        st.write("Remaining records:", len(reduced))

        st.caption(
            "Heuristic uncertainty range, "
            "not a calibrated confidence interval."
        )

    # TWIST 13.3
    elif twist == "13.3 Competing Menu Choices":

        st.subheader("Alternative Food Selection")

        unavailable = st.number_input(
            "Unavailable Dish Demand",
            0, 10000, 100
        )

        alternative = st.number_input(
            "Alternative Dish Demand",
            0, 10000, 80
        )

        rate1 = st.slider(
            "Substitution Scenario A (%)",
            0, 100, 30
        )

        rate2 = st.slider(
            "Substitution Scenario B (%)",
            0, 100, 60
        )

        results = []

        for name, rate in [
            ("Scenario A", rate1),
            ("Scenario B", rate2)
        ]:

            switched = round(
                unavailable * rate / 100
            )

            results.append({
                "Scenario": name,
                "Substitution (%)": rate,
                "Unavailable Dish Plan": 0,
                "Revised Alternative": (
                    alternative + switched
                ),
                "Unmet Demand": (
                    unavailable - switched
                )
            })

        st.dataframe(
            pd.DataFrame(results),
            use_container_width=True
        )

        st.info(
            "Only a fraction of customers switch. "
            "The remaining demand is unmet."
        )

    # TWIST 13.4
    elif twist == "13.4 Budget Restriction":

        st.subheader("Limited Ingredient Allocation")

        stock = st.number_input(
            "Available Ingredient Units",
            0, 10000, 80
        )

        demand_a = st.number_input(
            "Fried Rice Demand",
            0, 10000, 70
        )

        demand_b = st.number_input(
            "Tomato Rice Demand",
            0, 10000, 50
        )

        uncertainty_a = st.slider(
            "Fried Rice Forecast Uncertainty (%)",
            0, 100, 10
        )

        uncertainty_b = st.slider(
            "Tomato Rice Forecast Uncertainty (%)",
            0, 100, 30
        )

        # Prioritize lower forecast uncertainty
        if uncertainty_a <= uncertainty_b:

            plan_a = min(stock, demand_a)
            plan_b = min(
                stock - plan_a, demand_b
            )

        else:

            plan_b = min(stock, demand_b)
            plan_a = min(
                stock - plan_b, demand_a
            )

        used = plan_a + plan_b

        st.table(pd.DataFrame({
            "Dish": ["Fried Rice", "Tomato Rice"],
            "Demand": [demand_a, demand_b],
            "Planned": [plan_a, plan_b],
            "Unmet": [
                demand_a - plan_a,
                demand_b - plan_b
            ]
        }))

        c1, c2, c3 = st.columns(3)

        c1.metric("Stock Used", used)

        c2.metric(
            "Ingredient Balance", stock - used
        )

        c3.metric(
            "Unmet Demand",
            demand_a + demand_b - used
        )

        st.success("Ingredient limit respected.")

        st.caption(
            "Assumes one ingredient unit per portion. "
            "Lower uncertainty receives priority."
        )

    # TWIST 13.5
    elif twist == "13.5 Stockout Days":

        st.subheader("Sales vs Actual Demand")

        food = st.selectbox(
            "Food", sorted(df["Food"].unique())
        )

        day = st.selectbox(
            "Forecast Day",
            sorted(df["Day"].unique())
        )

        food_data = df[df["Food"] == food]

        stockout_dates = st.multiselect(
            "Mark Early Sold-Out Dates",
            sorted(food_data["Date"].unique())
        )

        simulated_sales = st.number_input(
            "Simulated Sales on Stockout Days",
            0, 10000, 50
        )

        modified = df.copy()

        mask = (
            modified["Date"].isin(stockout_dates)
            & (modified["Food"] == food)
        )

        # Simulate limited sales on stockout days
        modified.loc[mask, "Sold"] = (
            modified.loc[mask, "Sold"]
            .clip(upper=simulated_sales)
        )

        # Forecast treating sales as actual demand
        before = forecast(modified, day, food)

        # Exclude censored stockout observations
        corrected = modified[~mask]

        after = forecast(
            corrected,
            day,
            food,
            1 + 0.25 * len(stockout_dates)
        )

        if before is None or after is None:
            st.error("Insufficient historical data.")
            return

        c1, c2 = st.columns(2)

        c1.metric(
            "Without Stockout Flags", before[0]
        )

        c1.write(
            f"Range: {before[1]} - {before[2]}"
        )

        c2.metric(
            "Stockout-Aware Forecast", after[0]
        )

        c2.write(
            f"Range: {after[1]} - {after[2]}"
        )

        st.write(
            "Excluded stockout records:",
            int(mask.sum())
        )

        st.info(
            "Sold-out sales are a lower bound "
            "on demand, not true demand."
        )

        st.caption(
            "Stockout sales are simulated. "
            "Actual unmet demand remains unknown."
        )
