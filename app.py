import streamlit as st
from predict import predict_risk

st.title("AI Crime Prediction & Alert System")

crime = st.selectbox("Crime Type", [0,1,2,3])
location = st.number_input("Location Code",0)
area = st.selectbox("Area Type", [0,1,2])
day = st.selectbox("Day", [0,1,2,3,4,5,6])
time = st.selectbox("Time", [0,1,2,3])
weapon = st.selectbox("Weapon Used", [0,1])
repeat = st.selectbox("Repeated Area", [0,1])
age = st.selectbox("Suspect Age Group", [0,1])

if st.button("Predict Risk"):
    features = [crime,location,area,day,time,weapon,repeat,age]
    result = predict_risk(features)

    if result == 2:
        st.error("🚨 HIGH RISK")
    elif result == 1:
        st.warning("⚠ MEDIUM RISK")
    else:
        st.success("✅ LOW RISK")
