import streamlit as st 
import requests

st.title("FutureMe")

Name=st.text_input("enter Your Name")
goal=st.text_input("enter Your Goal")
struggle=st.text_input("enter Your Struggle")
age=st.text_input("enter your age")
oneYearVision=st.text_input("One Year Vision")
tone=st.selectbox("Select Tone",
    ["Brutally Honest"]
)
if st.button("Generate message"):
    response=requests.post(
        "http://127.0.0.1:5000/api/generate-futureme",
        json={
            "Name":Name,
            "age":age,
            "goal":goal,
            "struggle":struggle,
            "oneYearVision":oneYearVision,
            "tone":tone
        }
    )
    if response.status_code == 200:
        data = response.json()
        st.success(data["data"]["message"])
        st.success(data["data"]["message"])
        st.write("Future Identity:",data["data"]["futureIdentity"])
        st.write("Habit:",data["data"]["habit"])
        st.write("Warning:",data["data"]["warning"])
        st.write("Mantra:",data["data"]["mantra"])
    else:
        st.error(response.text)
        