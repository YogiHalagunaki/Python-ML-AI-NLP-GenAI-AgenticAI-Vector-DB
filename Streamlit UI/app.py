import streamlit as st 

st.title("Welcome to Streamlit application")

name=st.text_input("Enter your name")

if name is not None:
    st.write(f"this project is created by, {name}.")

age = st.slider("select your age", 0,100,28)

if age <= 18:
    st.write(f"child :  age is {age}")
elif age >=19 and age <= 60:
    st.write(f"adult person: age is {age}")
else:
    st.write(f"old persion: age is {age}")


options = ['python','Java','R','Pyspark','SQL','MongoDB']

st.selectbox("choose your language",options)

