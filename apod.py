from nasa_client import get_apod
from nasa_client import get_image

from datetime import date
import streamlit as st

st.title("🪐Astronomy Picture of the Day")

astro_date = st.date_input("Pick a date!", max_value = "today")

result = get_apod(astro_date)
result_img = get_image(result['hdurl'])

st.divider()

result_title = result["title"]

st.subheader(f":orange[{result_title}]")
st.write(astro_date.strftime('%d %B %Y'))
st.image(result_img)
st.html(result["explanation"])
