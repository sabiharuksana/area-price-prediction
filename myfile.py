import pickle
import streamlit as st
model1=pickle.load(open("area.pkl","rb"))

def myf1():
    st.title("Area price Prediction")
    st.write("Enter the area in square feet to predict the estimated property price.")
    area=st.number_input("Enter the area value(sq.ft)",
    min_value=1.0,
    value=100.0,
    step=1.0
    )
    pred=st.button("predict Price")

    if pred:
        op=model1.predict([[area]])
        price=round(op[0])
        st.success(f"Price of the area is : ₹{price:,.0f}")

myf1()