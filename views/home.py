import streamlit as st

from controllers.dashboard_Controller import (
    get_total_stops,
    get_total_arrests,
    get_drug_stops,
    get_searches,
    get_top10_drug_vehicle
)


def show_home():

    st.title("🚔 Police Checkpost Dashboard")

    total_stops = get_total_stops()
    total_arrests = get_total_arrests()
    drug_stops = get_drug_stops()
    searches = get_searches()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Stops",
            total_stops
        )

    with col2:
        st.metric(
            "Total Arrests",
            total_arrests
        )

    with col3:
        st.metric(
            "Drug Stops",
            drug_stops
        )

    with col4:
        st.metric(
            "Searches Conducted",
            searches
        )

    st.divider()

    st.subheader("Top 10 Drug Related Vehicles")

    df = get_top10_drug_vehicle()

    st.dataframe(df)