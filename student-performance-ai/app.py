import streamlit as st
import pandas as pd
from model import model

#Page configuration
st.set_page_config(
    page_title="Student Performance AI",
    page_icon="🎓"
)

st.sidebar.title("🎓 Student AI")

st.sidebar.write("Dashboard Navigation")

st.sidebar.info(
    "Enter student details to predict marks."
)

st.sidebar.divider()

st.sidebar.caption("Project: Student Performance AI")
st.sidebar.caption("Model: Linear Regression")

#Application title
st.title("🎓 Student Performance AI")

st.caption(
    "An intelligent dashboard for exploring student performance predictions."
)

st.divider()

st.header("📊 Student Details")


st.subheader("Predict Student Performace")

#Display a message
st.info("Our AI model will help prdict student marks.")

#input field
col1, col2 = st.columns(2)

with col1:
    study_hours = st.number_input(
        "Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=2.0
    )

with col2:
    attendance = st.number_input(
        "Attendance Percentage",
        min_value=0,
        max_value=100,
        value=75
    )

#Display entered value
st.write("Study Hours:",study_hours)

st.write("Attendence:",attendance,"%")

#button(prediction code)
st.divider()

st.header("🤖 AI Prediction")

if st.button("Predict Marks", use_container_width=True):

    new_student = pd.DataFrame({
        "Study_Hours": [study_hours]
    })

    prediction = model.predict(new_student)

    st.success("Prediction Completed!")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Predicted Marks",
            f"{prediction[0]:.2f}"
        )

    with col2:
        st.metric(
            "Study Hours",
            f"{study_hours}"
        )

    st.caption("Prediction generated using Linear Regression.")