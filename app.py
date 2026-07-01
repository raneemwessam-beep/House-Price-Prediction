import streamlit as st
import pandas as pd
import joblib

# Load the saved Linear Regression model
model = joblib.load("house_price_model.pkl")

st.title("🏡 House Price Prediction App")
st.write("This app predicts the price of a house based on its features.")

# Sidebar for user inputs
st.sidebar.header("Input House Features")

def user_input_features():
    area = st.sidebar.number_input("Area (sq ft)", min_value=1000, max_value=20000, value=5000, step=100)
    bedrooms = st.sidebar.slider("Bedrooms", 1, 6, 3)
    bathrooms = st.sidebar.slider("Bathrooms", 1, 4, 1)
    stories = st.sidebar.slider("Stories", 1, 4, 2)
    parking = st.sidebar.slider("Parking Spaces", 0, 3, 0)
    
    mainroad = st.sidebar.selectbox("Main Road Access?", ["yes", "no"])
    guestroom = st.sidebar.selectbox("Guest Room?", ["yes", "no"])
    basement = st.sidebar.selectbox("Basement?", ["yes", "no"])
    hotwaterheating = st.sidebar.selectbox("Hot Water Heating?", ["yes", "no"])
    airconditioning = st.sidebar.selectbox("Air Conditioning?", ["yes", "no"])
    prefarea = st.sidebar.selectbox("Preferred Area?", ["yes", "no"])
    furnishingstatus = st.sidebar.selectbox("Furnishing Status", ["furnished", "semi-furnished", "unfurnished"])

    # Convert inputs to match the one-hot encoded format expected by the model
    data = {
        'area': area,
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'stories': stories,
        'parking': parking,
        'mainroad_yes': True if mainroad == 'yes' else False,
        'guestroom_yes': True if guestroom == 'yes' else False,
        'basement_yes': True if basement == 'yes' else False,
        'hotwaterheating_yes': True if hotwaterheating == 'yes' else False,
        'airconditioning_yes': True if airconditioning == 'yes' else False,
        'prefarea_yes': True if prefarea == 'yes' else False,
        'furnishingstatus_semi-furnished': True if furnishingstatus == 'semi-furnished' else False,
        'furnishingstatus_unfurnished': True if furnishingstatus == 'unfurnished' else False
    }
    
    features = pd.DataFrame(data, index=[0])
    return features

df = user_input_features()

st.subheader("Selected Features:")
st.write(df)

# Prediction button
if st.button("Predict Price"):
    prediction = model.predict(df)
    st.success(f"🏠 Estimated House Price: ${prediction[0]:,.2f}")