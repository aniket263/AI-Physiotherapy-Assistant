import streamlit as st
import pandas as pd

# Page Title

st.title("AI Physiotherapy Assistant")
st.markdown("Real-Time Exercise Monitoring and Progress Tracking")


# Read CSV

df = pd.read_csv("history.csv")


# Workout History

st.subheader("Workout History")

st.dataframe(df)


# Total Repetitions

bicep = df[df["Exercise Name"] == "Bicep Curl"]["Reps"].sum()

squat = df[df["Exercise Name"] == "Squat"]["Reps"].sum()

shoulder = df[df["Exercise Name"] == "Shoulder Raise"]["Reps"].sum()


# Summary Cards

st.subheader("Total Repetitions")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Bicep Curl",
        bicep
    )

with col2:

    st.metric(
        "Squats",
        squat
    )

with col3:

    st.metric(
        "Shoulder Raises",
        shoulder
    )


# Bar Chart

st.subheader("Exercise Chart")


chart_df = pd.DataFrame({

    "Exercise": [

        "Bicep Curl",

        "Squat",

        "Shoulder Raise"

    ],

    "Reps": [

        bicep,

        squat,

        shoulder

    ]

})


st.bar_chart(

    chart_df.set_index("Exercise")

)