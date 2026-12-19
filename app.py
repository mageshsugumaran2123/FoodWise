
import streamlit as st
import pandas as pd
from model import predict_demand, mae, r2
from twists import show_twists

# Page configuration
st.set_page_config(
    page_title="FoodWise - HICET",
    page_icon="🍽️",
    layout="wide"
)

# Header
st.title("🍽️ FoodWise")
st.subheader("HICET - Shoba Canteen")
st.caption("Predict Smart. Cook Right. Waste Less.")

# Load dataset
df = pd.read_csv("canteen_data.csv")

# Sidebar
st.sidebar.title("FoodWise")
st.sidebar.info(
    "Smart Food Demand Prediction "
    "and Waste Reduction System"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Demand Prediction",
        "Historical Data",
        "Model Performance",
        "Unexpected Twists"
    ]
)
# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.header("Canteen Overview")

    total_prepared = df["Prepared"].sum()
    total_sold = df["Sold"].sum()
    total_wasted = df["Wasted"].sum()

    waste_percentage = (
        total_wasted / total_prepared
    ) * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Food Prepared", total_prepared)
    col2.metric("Food Sold", total_sold)
    col3.metric("Food Wasted", total_wasted)
    col4.metric(
        "Waste Percentage",
        f"{waste_percentage:.2f}%"
    )

    st.subheader("Food Sales Overview")

    food_summary = df.groupby("Food")[
        ["Prepared", "Sold", "Wasted"]
    ].sum()

    st.bar_chart(food_summary)

    st.subheader("Daily Food Wastage")

    daily_waste = df.groupby("Date")[
        "Wasted"
    ].sum()

    st.line_chart(daily_waste)

# ---------------- PREDICTION ----------------

elif page == "Demand Prediction":

    st.header("Food Demand Prediction")

    col1, col2 = st.columns(2)

    with col1:

        day = st.selectbox(
            "Select Day",
            ["Monday", "Tuesday", "Wednesday",
             "Thursday", "Friday", "Saturday"]
        )

        food = st.selectbox(
            "Select Food Item",
            ["Idli", "Fried Rice", "Samosa"]
        )

    with col2:

        situation = st.selectbox(
            "College Situation",
            [
                "Normal Day",
                "Low Attendance",
                "College Event",
                "Half Day",
                "Sudden Holiday"
            ]
        )

        already_prepared = st.number_input(
            "Already Prepared Portions",
            min_value=0,
            value=0,
            step=1
        )

    if st.button("Predict Demand", type="primary"):

        normal_demand = predict_demand(day, food)

        # Rule-based sudden demand adjustment
        factors = {
            "Normal Day": 1.0,
            "Low Attendance": 0.7,
            "College Event": 1.3,
            "Half Day": 0.5,
            "Sudden Holiday": 0.0
        }

        adjusted_demand = round(
            normal_demand * factors[situation]
        )

        additional_food = max(
            0, adjusted_demand - already_prepared
        )

        potential_surplus = max(
            0, already_prepared - adjusted_demand
        )

        st.divider()

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Normal Demand",
            normal_demand
        )

        c2.metric(
            "Updated Demand",
            adjusted_demand,
            delta=adjusted_demand - normal_demand
        )

        c3.metric(
            "Additional Food to Prepare",
            additional_food
        )

        st.subheader("Smart Recommendation")

        if situation == "Sudden Holiday":

            st.warning(
                "Stop further food preparation."
            )

        elif additional_food > 0:

            st.success(
                f"Prepare {additional_food} more "
                f"portions of {food}."
            )

        else:

            st.info(
                "No additional preparation required."
            )

        if potential_surplus > 0:

            st.warning(
                f"Potential surplus: "
                f"{potential_surplus} portions. "
                "Consider safe redistribution "
                "or discounted sales."
            )

        comparison = pd.DataFrame({
            "Quantity": [
                normal_demand,
                adjusted_demand,
                already_prepared
            ]
        }, index=[
            "Normal Demand",
            "Updated Demand",
            "Already Prepared"
        ])

        st.bar_chart(comparison)

# ---------------- HISTORICAL DATA ----------------

elif page == "Historical Data":

    st.header("Historical Canteen Records")

    selected_food = st.selectbox(
        "Filter Food Item",
        ["All", "Idli", "Fried Rice", "Samosa"]
    )

    if selected_food == "All":
        filtered_df = df
    else:
        filtered_df = df[
            df["Food"] == selected_food
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    st.download_button(
        "Download CSV",
        filtered_df.to_csv(index=False),
        "canteen_report.csv",
        "text/csv"
    )

# ---------------- MODEL PERFORMANCE ----------------

elif page == "Model Performance":

    st.header("Random Forest Model Performance")

    col1, col2 = st.columns(2)

    col1.metric(
        "Mean Absolute Error",
        f"{mae:.2f}"
    )

    col2.metric(
        "R² Score",
        f"{r2:.4f}"
    )

    st.write("Algorithm: Random Forest Regressor")
    st.write("Number of Trees: 100")
    st.write("Maximum Depth: 5")
    st.write("Total Dataset Records:", len(df))
    st.write("Training Split: 80%")
    st.write("Testing Split: 20%")

    st.info(
        "The model is trained and evaluated "
        "using simulated historical canteen data."
    )

# ---------------- UNEXPECTED TWISTS ----------------
elif page == "Unexpected Twists":

    show_twists(df)

# Footer
st.divider()
st.caption(
    "FoodWise | Hindusthan College of Engineering "
    "and Technology | Shoba Canteen"
)
