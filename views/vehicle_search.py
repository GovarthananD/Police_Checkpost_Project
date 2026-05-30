import streamlit as st

from controllers.dashboard_Controller import search_vehicle


def show_vehicle_search():

    st.title("🚗 Vehicle Search")

    vehicle = st.text_input(
        "Enter Vehicle Number"
    )

    if st.button("Search"):

        result = search_vehicle(vehicle)

        if result.empty:

            st.error(
                "Vehicle Not Found"
            )

        else:

            st.success(
                "Vehicle Found"
            )

            st.dataframe(result)