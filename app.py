import streamlit as st
import pickle
import pandas as pd

# Load the trained model
with open("student_performance_model.pkl", "rb") as file:
    model = pickle.load(file)

# App title
st.title("Student Performance Prediction System")

# App description
st.write("This app predicts student final exam marks.")

# Attendance input
attendance = st.number_input("Enter Attendance Percentage", min_value=0, max_value=100)

# Internal Test 1 input
test1 = st.number_input("Enter Internal Test 1 Marks", min_value=0, max_value=40)

# Internal Test 2 input
test2 = st.number_input("Enter Internal Test 2 Marks", min_value=0, max_value=40)

# Assignment score input
assignment = st.number_input("Enter Assignment Score", min_value=0, max_value=10)

# Daily study hours input
study_hours = st.number_input("Enter Daily Study Hours", min_value=0.0, max_value=12.0)

st.write("Attendance:", attendance)
st.write("Internal Test 1:", test1)
st.write("Internal Test 2:", test2)
st.write("Assignment Score:", assignment)
st.write("Daily Study Hours:", study_hours)

# Prediction button
if st.button("Predict"):

    prediction = model.predict(
        [[attendance, test1, test2, assignment, study_hours]]
    )

    marks = prediction[0]

    if marks >= 75:
        category = "Excellent"
    elif marks >= 50:
        category = "Average"
    else:
        category = "At Risk"

    if category == "Excellent":
        recommendation = "Great performance. Maintain your current study routine and attendance."

    elif category == "Average":
        recommendation = "Good progress, but there is room to improve. Increase study hours and focus more on internal tests."

    else:
        recommendation = "Needs serious improvement. Improve attendance, study daily, and seek help from teachers."

    st.subheader("Prediction Results")

    st.success(f"Predicted Final Marks: {round(marks, 2)}")

    st.info(f"Performance Category: {category}")

    st.subheader("Recommendation:")
    st.warning(recommendation)
    
    # Create data for visualization
chart_data = pd.DataFrame({
    "Feature": [
        "Attendance",
        "Internal Test 1",
        "Internal Test 2",
        "Assignment",
        "Study Hours"
    ],
    "Value": [
        attendance,
        test1,
        test2,
        assignment,
        study_hours
    ]
})

# Display chart
st.subheader("Student Input Analysis")
st.bar_chart(chart_data.set_index("Feature"))