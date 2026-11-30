import streamlit as st
from pathlib import Path

DATA = Path(__file__).parent

#st.set_page_config(
  #layout = "wide")

# Page 1: Astronomy Picture of the Day (NASA APOD)
apod = st.Page(DATA / "apod.py", title = "Astronomy Picture of the Day", icon = "📸")

page = st.navigation(
  [apod
  ]
)

page.run()