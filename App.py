import streamlit as st 
import joblib
import numpy as np 

st.title ("House Price Prediction App")
st.write("Du doan gia nha dua tren cac dac diem co ban ")

model=joblib.load("house_model.pkl")

area=st.number_input("Dien tich (m^2) ",40,300,100)
bedrooms=st.number_input("So phong ngu",1,5,3)
bathrooms=st.number_input("So phong tam",1,3,2)
distance=st.number_input("Khoang cach toi trung tam (km)",1.0,20.0,5.0)

if st.button("Du doan gia nha:"):
    x=np.array([[area,bedrooms,bathrooms,distance]])
    price=model.price(x)[0]
    st.success(f"Gia nha du doan :**{price:,.0f} USD***")