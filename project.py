import streamlit as st
import pandas as panda
import time

# Title screen with buttons and image cycling
st.title("Dungeon and Dragons")
st.write("Welcome to Dungeon and Dragons resource manager. Your go to application for keep track of your players items and abilities.")

if st.button("Access Character Log"):
    st.switch_page("pages/User_query_page.py")

placeholder = st.empty()

images = [
    "https://static0.srcdn.com/wordpress/wp-content/uploads/2026/11/dungeons-and-dragons-new-bariaur-species-irina-nordsol.jpg?q=49&fit=crop&w=825&dpr=2",
    "https://tse1.mm.bing.net/th/id/OIP.chhT_r_o08ZHQM44kcF3_wHaEK?r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://th.bing.com/th/id/OIP.A-Z4vD_NA03L7otCRozuPQHaDt?w=378&h=174&c=7&r=0&o=7&pid=1.7&rm=3"
]

while True:
    for img in images:
        placeholder.image(img, use_container_width=True)
        time.sleep(4)


