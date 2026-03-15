import streamlit as st
import pickle
import numpy as np
import pandas as pd

st.set_page_config(page_title="House Price Predictor", layout="wide")

# load model
model = pickle.load(open("model/house_price_model.pkl","rb"))

# Title
st.title("🏠 Smart House Price Predictor")
st.write("AI Powered Real Estate Price Estimation")

# Layout
col1, col2 = st.columns(2)

# LEFT SIDE INPUT
with col1:

    st.header("Enter House Details")

    location = st.selectbox("Location",["Delhi",
"Mumbai",
"Kolkata",
"Chennai",
"Bangalore",
"Hyderabad",
"Ahmedabad",
"Pune",
"Surat",
"Jaipur",
"Lucknow",
"Kanpur",
"Nagpur",
"Indore",
"Bhopal",
"Patna",
"Ludhiana",
"Agra",
"Nashik",
"Vadodara",
"Faridabad",
"Meerut",
"Rajkot",
"Kalyan",
"Vasai",
"Varanasi",
"Srinagar",
"Aurangabad",
"Dhanbad",
"Amritsar",
"Navi Mumbai",
"Allahabad",
"Ranchi",
"Howrah",
"Coimbatore",
"Jabalpur",
"Gwalior",
"Vijayawada",
"Jodhpur",
"Madurai",
"Raipur",
"Kota",
"Chandigarh",
"Guwahati",
"Solapur",
"Hubli",
"Tiruchirappalli",
"Bareilly",
"Mysore",
"Tiruppur",
"Gurgaon",
"Aligarh",
"Jalandhar",
"Bhubaneswar",
"Salem",
"Warangal",
"Guntur",
"Bhiwandi",
"Saharanpur",
"Gorakhpur",
"Bikaner",
"Amravati",
"Noida",
"Jamshedpur",
"Bhilai",
"Cuttack",
"Firozabad",
"Kochi",
"Nellore",
"Bhavnagar",
"Dehradun",
"Durgapur",
"Asansol",
"Rourkela",
"Nanded",
"Kolhapur",
"Ajmer",
"Akola",
"Gulbarga",
"Jamnagar",
"Ujjain",
"Loni",
"Siliguri",
"Jhansi",
"Ulhasnagar",
"Jammu",
"Sangli",
"Mangalore",
"Erode",
"Belgaum",
"Ambattur",
"Tirunelveli",
"Malegaon"])

    size = st.slider("Size (sqft)",500,5000)

    bedrooms = st.selectbox("Bedrooms",[1,2,3,4,5,6,7,8,9,10])

    bathrooms = st.selectbox("Bathrooms",[1,2,3,4,5,6,7,8,9,10])

    water = st.selectbox("Water Availability",["Yes","No"])

    electricity = st.selectbox("Electricity Availability",["Yes","No"])

    parking = st.selectbox("Parking",["Yes","No"])

    age = st.slider("House Age",0,30)

# RIGHT SIDE RESULT
with col2:

    st.header("Prediction Result")

    if st.button("Predict Price"):

        water = 1 if water=="Yes" else 0
        electricity = 1 if electricity=="Yes" else 0
        parking = 1 if parking=="Yes" else 0

        location_dict={"Pune":0,"Mumbai":1,"Solapur":2,"Delhi":3}

        location=location_dict[location]

        data=np.array([[location,size,bedrooms,bathrooms,water,electricity,parking,age]])

        prediction=model.predict(data)

        st.success(f"Estimated Price: ₹ {int(prediction[0]):,}")

        st.balloons()

# Price Chart Section
st.subheader("Average House Price by City")

data = {
    "City":["Pune","Mumbai","Solapur","Delhi"],
    "Average Price":[8000000,11000000,4800000,8500000]
}

df = pd.DataFrame(data)

st.bar_chart(df.set_index("City"))