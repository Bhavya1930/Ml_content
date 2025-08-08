import streamlit as st
import pandas as pd
from PIL import Image

st.title("Voting user Profile")
check=st.checkbox("Click here to upload picture")
if check:
    im=st.sidebar.file_uploader("Upload file",type=("jpg","png","jpeg"))
    if im:
        i=Image.open(im).convert("RGB")
        


data=pd.read_csv("C:\\Users\\bhavy\\OneDrive\\Desktop\\Iris.csv")

#st.title("Hie Hello guys welcome")
# st.write("lets do something fun")
# st.dataframe(data)
# st.table(data)
name=st.sidebar.text_input("Enter the name")
age=st.sidebar.slider("Enter the age",0,80)
rad=st.sidebar.radio("Gender",("Male","Female"))
add=st.sidebar.text_input("Enter Address")
ph=st.sidebar.text_input("Enter phn no")
sub=st.sidebar.button("Submit")


if sub:
    st.write(name)
    st.write(age)
    st.write(rad)
    st.write(add)
    st.write(ph)
    st.image(i)


# check=st.checkbox("Click Here")