import streamlit as st
import plotly.express as px

from controllers.dashboard_Controller import get_country_stops


def show_analytics():

    st.title("📊 Analytics Dashboard")

    df = get_country_stops()

    st.subheader("Stops by Country")

    fig = px.bar(
        df,
        x="country_name",
        y="total_stops",
        title="Traffic Stops by Country"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(df)