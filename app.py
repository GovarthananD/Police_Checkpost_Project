import streamlit as st

from views.home import show_home
from views.analytics import show_analytics
from views.vehicle_search import show_vehicle_search


st.set_page_config(
    page_title="Police Checkpost Dashboard",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Home",
        "Analytics",
        "Vehicle Search"
    ]
)

if page == "Home":

    show_home()

elif page == "Analytics":

    show_analytics()

elif page == "Vehicle Search":

    show_vehicle_search()