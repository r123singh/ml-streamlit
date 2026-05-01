import streamlit as st

st.set_page_config(
    page_title="Data Science Portfolio",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://www.google.com",
        "Report a bug": "https://www.google.com",
        "About": "https://www.google.com"
    }
)
pages = {"Data Science Projects": [
    st.Page("zomato_analysis.py", title="🍴 Zomato Analysis"),
    st.Page("house_predictor.py", title="🏠 House Price Prediction"),
    st.Page("movie_revenue_predictor.py", title="🎥 Movie Revenue Prediction"),
    st.Page("iris_flower_classifier.py", title="🌸 Iris Flower Classifier")
]}

pg = st.navigation(pages)
pg.run()

