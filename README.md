# Smart Student Performance Prediction System Using Machine Learning

## Project Overview

The Smart Student Performance Prediction System is a machine learning application that predicts a student's final exam marks based on academic and study-related factors.

The system helps identify student performance levels and provides personalized recommendations for improvement.

## Objectives

* Predict final exam marks using machine learning
* Classify students as:

  * Excellent
  * Average
  * At Risk
* Provide recommendations for academic improvement
* Display visual analytics through an interactive dashboard
* Deploy the application using Streamlit

---

## Dataset Features

The model uses the following input features:

* Attendance (%)
* Internal Test 1 (out of 40)
* Internal Test 2 (out of 40)
* Assignment Score (out of 10)
* Daily Study Hours

Target Variable:

* Final Exam Marks (out of 100)

---

## Data Preprocessing

* Checked dataset structure using `info()`
* Verified missing values
* Verified duplicate records
* Removed Student_ID column
* Prepared features and target variables

---

## Exploratory Data Analysis

Correlation with Final Exam Marks:

| Feature           | Correlation |
| ----------------- | ----------- |
| Attendance (%)    | 0.7256      |
| Internal Test 2   | 0.6910      |
| Internal Test 1   | 0.6892      |
| Assignment Score  | 0.6694      |
| Daily Study Hours | 0.4129      |

Key Insight:

Attendance showed the strongest correlation with final exam marks.

---

## Machine Learning Models

### Linear Regression

* MAE: 3.67
* RMSE: 4.62
* R² Score: 0.83

### Decision Tree Regressor

* MAE: 5.75
* RMSE: 7.23
* R² Score: 0.58

### Random Forest Regressor

* MAE: 4.16
* RMSE: 5.25
* R² Score: 0.78

### Best Model

Linear Regression achieved the highest R² score and lowest prediction error, making it the selected model for deployment.

---

## Performance Classification

Students are categorized based on predicted marks:

| Category  | Marks Range |
| --------- | ----------- |
| Excellent | ≥ 75        |
| Average   | 50 – 74     |
| At Risk   | < 50        |

---

## Features of the Application

* Student data input interface
* Final marks prediction
* Performance classification
* Personalized recommendations
* Visual analytics using bar charts
* Interactive Streamlit dashboard

---

## Technologies Used

* Python
* Pandas
* Scikit-learn
* Pickle
* Streamlit

---

## Project Structure

```text
Student-Performance-Prediction-System/
│
├── app.py
├── student_performance_model.pkl
├── requirements.txt
├── StudentPerformance.ipynb
└── README.md
```

## How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Deployment

The application has been deployed using Streamlit Community Cloud.

Deployment Link:

https://student-performance-prediction-system-h3xjv2nruoz6cvfucs8wfz.streamlit.app/

---

## Future Improvements

* Support for larger real-world student datasets
* Additional performance indicators
* Improved recommendation system
* Enhanced dashboard visualizations

---

## Author

Pavithra A

B.Sc. Data Science
