import streamlit as st
import numpy as np
import joblib
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import base64

def set_background(image_path):
    with open(image_path, "rb") as image:
        encoded = base64.b64encode(image.read()).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        /* Dark overlay for readability */
        .stApp::before {{
            content: "";
            position: fixed;
            inset: 0;
            background: rgba(0,0,0,0.45);
            z-index: -1;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

st.markdown("""
<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background-color: #151515;
        padding: 20px;
    }
    .sidebar .stSlider {
        color: red;
    }
    .sidebar .stMarkdown h2 {
        color: red;
        font-weight: bold;
    }

    /* Center header styling */
    .main .stMarkdown h1 {
        font-family: Arial, sans-serif;
        color: #fff;
        font-size: 20px;
        text-align: center;
        margin-bottom: 10px;
    }

    .main .stMarkdown p {
        font-family: Arial, sans-serif;
        color: #d9d9d9;
        font-size: 20px;
        text-align: center;
        margin-bottom: 30px;
    }

    /* Main content styling */
    .main {
        background-color: #202020;
    }

    .stPlotlyChart {
        background-color: #333;
        padding: 10px;
        border-radius: 10px;
    }

    /* Prediction result styling */
    .result-box {
        background-color: #2b2b2b;
        padding: 20px;
        border-radius: 10px;
        margin-top: 20px;
    }
    
    .rainfall-result {
        font-size: 30px;
        color: white;
        text-align: center;
        font-weight: bold;
    }
    
    .rainfall-result.red {
        color: red;
    }
    
    .rainfall-result.green {
        color: green;
    }
    </style>
""", unsafe_allow_html=True)

# st.markdown("""
# <style>

# /* Sidebar Background */
# [data-testid="stSidebar"]{
#     background:#1E1E2E;
# }

# /* Slider Label */
# [data-testid="stSidebar"] label{
#     color:white;
#     font-size:17px;
#     font-weight:600;
# }

# .stSlider > div > div > div > div{
#     background:#F97316 !important;
# }

# .stSlider div[role="slider"]{
#     background:#EA580C !important;
#     border:3px solid white !important;
# }
# /* Inactive Track */
# .stSlider div[data-baseweb="slider"] > div{
#     background:#404040;
#     height:8px;
#     border-radius:10px;
# }

# /* Slider Handle */
# .stSlider div[role="slider"]{
#     background:#2563EB !important;
#     border:3px solid white !important;
#     width:22px;
#     height:22px;
# }

# /* Slider Value */
# .stSlider span{
#     color:#60A5FA !important;
#     font-weight:bold;
#     font-size:16px;
# }

# </style>
# """, unsafe_allow_html=True)

st.markdown("""
<style>

.stButton>button{
    width:100%;
    background:#2563EB;
    color:white;
    border:none;
    border-radius:10px;
    padding:12px;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1D4ED8;
    transform:scale(1.02);
}

</style>
""", unsafe_allow_html=True)

# Function to create a radar chart using Plotly
# def create_radar_chart(categories, values, title):
#     """Create a radar chart using Plotly."""
#     values += values[:1]  # Close the loop for radar chart
#     categories += categories[:1]  # Close the loop for radar chart

#     # Create radar chart
#     fig = go.Figure()

#     fig.add_trace(go.Scatterpolar(
#         r=values,
#         theta=categories,
#         fill='toself',
#         name='Input Features'
#     ))

#     fig.update_layout(
#         polar=dict(
#             radialaxis=dict(visible=True, range=[0, 100])
#         ),
#         showlegend=False,
#         title=title
#     )
    
#     return fig

# Loading the model
def load_model(filepath):
    try:
        model_data = joblib.load("rainfall_prediction_model.pkl")
        return model_data["model"], model_data["features_names"]
    except Exception as e:
        st.error(f"Error loading model: {e}")
        st.stop()

# Title and Description
st.markdown("<h1>Rainfall Prediction System</h1>", unsafe_allow_html=True)
st.markdown("""
    <p>Please connect this app to your environmental data to predict whether rainfall is likely. Adjust the parameters in the sidebar to update the inputs and view the prediction results.</p>
""", unsafe_allow_html=True)

# Sidebar for inputs
# st.sidebar.header("Environmental Measurements")

# # Load the model and feature names
# model, feature_names = load_model("rainfall_prediction_model.pkl")

# # Input sliders for the features
# input_values = []
# for feature in feature_names:
#     if feature == "pressure":
#         value = st.sidebar.slider("Pressure (hPa)", 950, 1050, 1010)
#     elif feature == "dewpoint":
#         value = st.sidebar.slider("Dew Point (°C)", -10, 50, 20)
#     elif feature == "humidity":
#         value = st.sidebar.slider("Humidity (%)", 0, 100, 50)
#     elif feature == "cloud":
#         value = st.sidebar.slider("Cloud Cover (%)", 0, 100, 50)
#     elif feature == "sunshine":
#         value = st.sidebar.slider("Sunshine (hours)", 0.0, 24.0, 5.0)
#     elif feature == "winddirection":
#         value = st.sidebar.slider("Wind Direction (degrees)", 0, 360, 180)
#     elif feature == "windspeed":
#         value = st.sidebar.slider("Wind Speed (m/s)", 0.0, 25.0, 5.0)
#     else:
#         value = st.sidebar.slider(feature, 0, 100, 50)
#     input_values.append(value)


# Sidebar for inputs
st.sidebar.header("🌦 Environmental Measurements")

# Load the model
model, feature_names = load_model("rainfall_prediction_model.pkl")

# Temperature Section
with st.sidebar.container(border=True):
    st.subheader("🌡 Temperature")
    pressure = st.slider("Pressure (hPa)", 950, 1050, 1010)
    dewpoint = st.slider("Dew Point (°C)", -10, 50, 20)

# Atmosphere Section
with st.sidebar.container(border=True):
    st.subheader("☁ Atmosphere")
    humidity = st.slider("Humidity (%)", 0, 100, 50)
    cloud = st.slider("Cloud Cover (%)", 0, 100, 50)

# Sunshine Section
with st.sidebar.container(border=True):
    st.subheader("☀ Sunshine")
    sunshine = st.slider("Sunshine (hours)", 0.0, 24.0, 5.0)

# Wind Section
with st.sidebar.container(border=True):
    st.subheader("💨 Wind")
    winddirection = st.slider("Wind Direction (degrees)", 0, 360, 180)
    windspeed = st.slider("Wind Speed (m/s)", 0.0, 25.0, 5.0)

# Store values in the correct order expected by the model
input_values = [
    pressure,
    dewpoint,
    humidity,
    cloud,
    sunshine,
    winddirection,
    windspeed
]
# Create a radar chart for input features
# st.subheader("Input Feature Visualization")
# fig = create_radar_chart(feature_names, input_values, "Input Feature Radar Chart")
# st.plotly_chart(fig)

# st.subheader("Input Feature Visualization")

# df = pd.DataFrame({
#     "Feature": [
#         "Pressure",
#         "Dew Point",
#         "Humidity",
#         "Cloud Cover",
#         "Sunshine",
#         "Wind Direction",
#         "Wind Speed"
#     ],
#     "Value": input_values
# })

# fig = px.bar(
#     df,
#     x="Feature",
#     y="Value",
#     color="Value",
#     text="Value",
#     color_continuous_scale="Blues"
# )

# fig.update_layout(
#     title="Environmental Measurements",
#     xaxis_title="Weather Features",
#     yaxis_title="Measured Value",
#     plot_bgcolor="#202020",
#     paper_bgcolor="#202020",
#     font=dict(color="white"),
#     height=500
# )

# st.plotly_chart(fig, use_container_width=True)

st.subheader("Input Feature Visualization")

normalized_values = [
    (input_values[0]-950)/(1050-950)*100,
    (input_values[1]+10)/(50+10)*100,
    input_values[2],
    input_values[3],
    input_values[4]/24*100,
    input_values[5]/360*100,
    input_values[6]/25*100
]

df = pd.DataFrame({
    "Feature": [
        "Pressure",
        "Dew Point",
        "Humidity",
        "Cloud Cover",
        "Sunshine",
        "Wind Direction",
        "Wind Speed"
    ],
    "Normalized Value": normalized_values
})

fig = px.bar(
    df,
    x="Feature",
    y="Normalized Value",
    color="Normalized Value",
    text=df["Normalized Value"].round(1),
    color_continuous_scale="Turbo"
)

fig.update_layout(
    title="Normalized Environmental Measurements",
    yaxis_title="Normalized Value (%)",
    plot_bgcolor="#9078B3",
    paper_bgcolor="#020A02",
    font=dict(color="white"),
    height=500
)

st.plotly_chart(fig, use_container_width=True)



# Prediction button and result display
if st.sidebar.button("Predict"):
    try:
        # Prepare input data for prediction
        input_data = np.array(input_values[:7]).reshape(1, -1)

        # Make prediction
        prediction = model.predict(input_data)
        if prediction[0] == 1:
            set_background("images/rainy.jpg")
        else:
            set_background("images/sunny.jpg")

        # Normalize values
        normalized_values = [
            (input_values[0]-950)/(1050-950)*100,
            (input_values[1]+10)/(50+10)*100,
            input_values[2],
            input_values[3],
            input_values[4]/24*100,
            input_values[5]/360*100,
            input_values[6]/25*100
        ]

        df = pd.DataFrame({
            "Feature":[
                "Pressure",
                "Dew Point",
                "Humidity",
                "Cloud Cover",
                "Sunshine",
                "Wind Direction",
                "Wind Speed"
            ],
            "Normalized Value":normalized_values
        })

        # Display prediction result
        # st.subheader("Prediction Results")
        # result_color = "red" if prediction[0] == 1 else "green"
        # result_text = "Rainfall is Likely" if prediction[0] == 1 else "No Rainfall Expected"
        
        # st.markdown(f"""
        #     <div class="result-box">
        #         <p class="rainfall-result {result_color}">{result_text}</p>
        #     </div>
        # """, unsafe_allow_html=True)

        
        st.subheader("Prediction Results")

        if prediction[0] == 1:
            icon = '<i class="fa-solid fa-cloud-rain"></i>'
            result_text = "Rainfall is Likely"
            result_color = "#4FC3F7"
        else:
            icon = '<i class="fa-solid fa-sun"></i>'
            result_text = "No Rainfall Expected"
            result_color = "#FFD54F"

        st.markdown(f"""
        <div style="
            background:#2b2b2b;
            padding:35px;
            border-radius:15px;
            text-align:center;
        ">

        <div style="
            font-size:70px;
            color:{result_color};">
            {icon}
        </div>

        <h2 style="
            color:{result_color};
            margin-top:15px;">
            {result_text}
        </h2>

        </div>
        """, unsafe_allow_html=True)
    except Exception as e:
        st.error(f"Error during prediction: {e}")

