import streamlit as st
import pandas as pd
from model import model, df

#Page configuration
st.set_page_config(
    page_title="Student Performance AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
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

with st.container(border=True):

    st.header("📊 Student Details")

    st.subheader("Predict Student Performance")

    st.write(
        "Enter the student's details below "
        "to generate a marks prediction."
    )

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

#button(prediction code)
st.divider()

with st.container(border=True):

    st.header("🤖 AI Prediction")

    st.write(
        "Generate a marks prediction using "
        "our trained Linear Regression model."
    )

    st.divider()

    if st.button("🚀 Predict Marks", use_container_width=True):

        new_student = pd.DataFrame({
            "Study_Hours": [study_hours]
        })

        prediction = model.predict(new_student)

        st.success("Prediction generated successfully!")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Predicted Marks",
                f"{prediction[0]:.2f}"
            )

        with col1:
            st.progress(
            min(max(float(prediction[0]) / 100, 0.0), 1.0)
             )
            st.caption("Predicted marks out of 100")

        with col2:
            st.metric(
                "Study Hours",
                f"{study_hours:.1f}"
            )

        st.caption(
            "Prediction generated using Linear Regression."
        )

        st.info(
            f"Based on {study_hours:.1f} study hours, "
            f"the model predicts approximately "
            f"{prediction[0]:.2f} marks."
        )

        st.caption(
            "Note: This is an estimated prediction, not a guaranteed result. "
            "The current model uses study hours only. "
            "Attendance is not included in the prediction."
        )

        st.divider()

with st.container(border=True):

    st.header("📊 Study Hours vs Academic Performance")

    st.write(
        "Explore how study hours relate to marks "
        "in our sample student dataset."
    )

    chart_data = df.rename(
    columns={
        "Study_Hours": "Study Hours"
    }
)

st.divider()

with st.container(border=True):

    st.header("📊 Study Hours vs Academic Performance")

    st.write(
        "Explore the relationship between study hours "
        "and marks in our sample dataset."
    )

    # Prepare actual student records
    chart_data = df.rename(
        columns={"Study_Hours": "Study Hours"}
    ).copy()

    chart_data["Record Type"] = "Actual Sample Data"

    # Predict marks for the current input
    current_student = pd.DataFrame({
        "Study_Hours": [study_hours]
    })

    current_prediction = model.predict(current_student)

    # Create a separate row for the prediction
    prediction_point = pd.DataFrame({
        "Study Hours": [study_hours],
        "Marks": [float(current_prediction[0])],
        "Record Type": ["AI Prediction"]
    })

    # Combine actual data and prediction
    chart_data = pd.concat(
        [chart_data, prediction_point],
        ignore_index=True
    )

    st.scatter_chart(
        chart_data,
        x="Study Hours",
        y="Marks",
        color="Record Type",
        x_label="Study Hours",
        y_label="Marks"
    )

    st.caption(
        "Actual Sample Data = existing dataset records. "
        "AI Prediction = model estimate for the current input."
    )