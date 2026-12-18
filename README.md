# 365 Days of Building AI

Welcome to my 365 Days of Building AI challenge!

## About This Challenge
I am learning Python, Artificial Intelligence, and Generative AI by building projects every day.


## Day 1: Hello AI
- Created my first Python program.
- Learned how to use the `print()` function.
- Ran a Python file from the terminal.
- Practiced Git and GitHub basics.
- Uploaded my code to GitHub.

## Technologies
- Python
- Git
- GitHub
- VS Code

## Goal
Build my programming skills step by step and develop a portfolio of AI projects over 365 days.

**Day 1 completed! 🚀**

# Day 2: MiniBot — My First Chatbot

## Project Overview
MiniBot is a simple rule-based chatbot built using Python. It responds to user messages by checking them against predefined rules.

## Concepts Learned
- Strings and text input
- `if`, `elif`, and `else` conditions
- Comparing strings using `==`
- Using `.strip()` to remove extra spaces
- Using `.lower()` to normalize text
- `while` loops to repeat conversations
- `break` to stop the loop

## Features
- Responds to greetings
- Answers "How are you?"
- Responds to "What is your name?"
- Responds to "Thank you"
- Stops when the user types `bye`
- Handles uppercase and extra spaces in messages

## How to Run
1. Install Python 3.
2. Open a terminal in the project folder.
3. Run:

   `python day02_first_chatbot.py`

## What I Learned
I learned how to use Python conditions and loops to create an interactive chatbot. I also learned that a rule-based chatbot follows predefined rules rather than learning patterns from a training dataset.

## Next Steps
- Add more responses.
- Improve how unknown messages are handled.
- Explore machine learning and build a model that learns from data.

## Day 3: My First Machine Learning Model

**Project:** Study-Hours Score Predictor

### What I built
- Created my first machine-learning model using Python and scikit-learn.
- Used Linear Regression to learn a pattern from example data.
- Trained the model using study hours and corresponding practice scores.
- Predicted a score for a new input.
- Inspected the learned coefficient and intercept.
- Compared predictions with the training data.

### What I learned
- The difference between rule-based programming and machine learning.
- Training data, model fitting, and predictions.
- Linear regression and the equation `y = wx + b`.
- Coefficients and intercepts.
- How to use scikit-learn in Python.
- Git commits, rebasing, and pushing code to GitHub.

### Project file
- `day03_first_ml_model.py`

**Status:** Completed ✅

**Note:** This project uses a small, invented dataset for learning. Its predictions are a demonstration and are not reliable estimates of real exam scores.


## Day 4: Testing and Evaluating a Machine Learning Model

**Project:** Evaluate a Linear Regression Model

### What I built
- Split a dataset into training and testing sets using `train_test_split`.
- Trained a Linear Regression model using only the training data.
- Predicted scores for unseen test examples.
- Compared predictions with actual target values.
- Calculated Mean Absolute Error (MAE) using scikit-learn.

### What I learned
- The difference between training data and test data.
- Why test data should be kept separate during training.
- How prediction errors are calculated.
- How MAE summarizes the average absolute prediction error.
- Why a small test set and artificial data do not prove real-world performance.

### Project file
- `day04_testing_ml_model.py`

**Status:** Completed ✅

## Day 5: Making Predictions with Machine Learning

**Project:** Predicting Values with Linear Regression

### What I built
- Trained a Linear Regression model using scikit-learn.
- Made predictions for individual and multiple inputs.
- Accepted user input with Python's `input()` and `float()`.
- Rounded predictions for cleaner output.

### What I learned
- How a trained model predicts values for new inputs.
- The difference between training a model and using it for prediction.
- Why scikit-learn expects input features in a 2D structure.
- How to use `round()` to format floating-point predictions.
- How to debug a machine learning input-shape error.

### Project file
- `day05_making_predictions.py`

**Note:** The dataset uses artificial values for learning and does not reliably predict real exam scores.

**Status:** Completed ✅

## Day 6: Underfitting and Overfitting

### What I learned
- Understood the difference between underfitting and overfitting.
- Used NumPy to prepare input features for a machine learning model.
- Trained a Linear Regression model using scikit-learn.
- Split data into training and testing sets.
- Evaluated predictions using Mean Squared Error (MSE).
- Compared training error with test error.
- Learned why testing on unseen data is important.

### Project
Created `day06_underfitting_overfitting.py` to explore how a simple linear regression model performs when predicting squared values.

### Experiment results
- Training examples: 4
- Number of features: 1
- Training MSE: 1.0
- Test MSE: 73.0

The model underfits the squared pattern because it uses only the original input feature `x` rather than `x²`.

### Key takeaway
A model should be evaluated on unseen data, not just the data it was trained on. Training performance alone does not guarantee good predictions on new examples.


## Day 7 – Visualizing Predictions

**Project:** Linear Regression with Visualization

### Concepts Learned
- Linear Regression
- Model training using `fit()`
- Predictions using `predict()`
- Training and testing data splitting
- Prediction errors
- Mean Absolute Error (MAE)
- Slope and intercept
- Data visualization using Matplotlib

### Implementation
Built a Linear Regression model to predict examination scores based on study hours.

### Model Equation
y = 10x + 0

### Results
- Training observations: 4
- Testing observations: 2
- Testing MAE: 0.0
- Predicted score for 7 study hours: 70

### Libraries Used
- NumPy
- Matplotlib
- Scikit-learn

### Key Learning
Learned how to train a regression model, predict unseen data, evaluate prediction errors, and visualize predictions.

## Day 8 – Exploring Datasets with Pandas

**Project:** Exploring a Student Performance Dataset

### Concepts Learned
- Introduction to Pandas
- Creating DataFrames
- Exploring datasets using head() and tail()
- Understanding dataset shape and columns
- Inspecting data using info()
- Statistical analysis using describe()
- Selecting individual and multiple columns
- Understanding features (X) and target (y)
- Calculating the mean

### Implementation
Created a student dataset containing study hours and marks. Used Pandas to explore the dataset, understand its structure, select features and target, and calculate average marks.

### Results
- Number of rows: 5
- Number of columns: 3
- Feature: Study_Hours
- Target: Marks
- Average marks: 30.0

### Libraries Used
- Pandas

### Key Learning
Learned how to create, inspect, and analyze datasets using Pandas and prepare features and targets for machine learning.

## Day 9 – Handling Missing Data with Pandas

**Project:** Identifying and Handling Missing Values

### Concepts Learned
- Understanding missing data (NaN)
- Identifying missing values using isnull()
- Counting missing values using sum()
- Removing missing values using dropna()
- Replacing missing values using fillna()
- Calculating averages using mean()

### Implementation
Created a student dataset containing missing values. Identified missing entries, removed incomplete rows, and replaced missing numerical values using column averages.

### Results
- Original records: 5
- Missing Study_Hours values: 1
- Missing Marks values: 1
- Records after dropna(): 3
- Records after fillna(): 5
- Replaced Study_Hours with: 3.0
- Replaced Marks with: 27.5

### Library Used
- Pandas

### Key Learning
Learned how to identify, remove, and replace missing values to prepare datasets for machine learning.


## Day 10 – Feature Scaling

**Project:** Applying Feature Scaling to a Student Dataset

### Concepts Learned
- Understanding feature scaling
- Min-Max Scaling
- Standardization
- Using MinMaxScaler
- Using StandardScaler
- Understanding mean and standard deviation

### Implementation
Created a student dataset and applied Min-Max Scaling and Standardization using Scikit-learn.

### Results
- Min-Max scaled values ranged from 0 to 1.
- Standardized values were centered around 0.
- Successfully applied both scaling techniques.

### Libraries Used
- Pandas
- Scikit-learn

### Key Learning
Learned how feature scaling transforms numerical features into comparable scales before applying suitable machine learning algorithms.

## Day 11 – Encoding Categorical Data

**Project:** Converting Categorical Data into Numerical Data

### Concepts Learned
- Understanding categorical data
- Label Encoding
- One-Hot Encoding
- Ordinal and Nominal data
- Using LabelEncoder
- Using Pandas get_dummies()

### Implementation
Created a student dataset containing categorical subject information. Applied Label Encoding to convert subjects into numerical values and One-Hot Encoding to create separate binary columns.

### Results
- English: 0
- Maths: 1
- Science: 2
- Successfully created three One-Hot Encoded columns.
- Converted categorical text into numerical representations.

### Libraries Used
- Pandas
- Scikit-learn

### Key Learning
Learned how to convert categorical data into numerical representations so that machine learning algorithms can process it.

## Day 12 - Detecting and Handling Outliers

### Topics Learned
- Understanding outliers
- Quartiles (Q1 and Q3)
- Interquartile Range (IQR)
- Detecting outliers using the IQR method
- Visualizing outliers using boxplots
- Handling outliers using capping

### Practical Implementation
- Created a dataset using Pandas.
- Calculated Q1, Q3 and IQR.
- Identified potential outliers using lower and upper bounds.
- Visualized outliers using Matplotlib.
- Applied capping using the clip() method.

### Key Learning
Outliers are unusual values that can affect machine learning models.
They should be investigated before removing or modifying them.


## Day 13 - Complete Data Preprocessing Workflow

### Topics Learned
- Dataset exploration using Pandas
- Handling missing values using fillna()
- Removing duplicate records
- Detecting outliers using IQR
- Handling outliers using capping
- One-Hot Encoding
- Feature Scaling using MinMaxScaler
- Final dataset verification

### Practical Implementation
Created a complete data preprocessing workflow
using a manually created student dataset.

### Key Learning
Data preprocessing prepares raw data for
machine learning by cleaning and transforming it.


## Day 14 - Student Data Cleaner Mini Project

### Topics Learned
- Dataset exploration using Pandas
- Handling missing values
- Detecting and handling outliers using IQR
- One-Hot Encoding
- Feature Scaling using MinMaxScaler
- Final dataset verification

### Mini Project
Created a Student Data Cleaner using Python,
Pandas, NumPy and Scikit-learn.

### Final Results
- 10 rows and 6 columns
- No missing values
- No duplicate rows
- Outliers handled
- Categorical data encoded
- Numerical features scaled

### Key Learning
Data preprocessing transforms raw data into
a clean format suitable for machine learning.

## Day 15 - Student Performance AI (Part 1)

### Topics Learned
- Linear Regression
- Slope and Intercept
- Model Training using `fit()`
- Predictions using `predict()`
- Mean Absolute Error (MAE)
- Training and Testing Data
- Train-Test Split

### Project
Started building Student Performance AI, a machine learning application that predicts student marks based on study hours.

### Implementation
- Created a student dataset using Pandas.
- Trained a Linear Regression model using Scikit-learn.
- Predicted marks for new students.
- Evaluated predictions using MAE.
- Split the dataset into training and testing sets.

### Technologies Used
- Python
- Pandas
- Scikit-learn

### Key Learning
Learned how Linear Regression identifies relationships in data and uses them to make numerical predictions.

### Project Progress
Successfully built the first working prediction model for Student Performance AI. More features and a user interface will be added in upcoming days.

## Day 16 - Understanding Cost Function (MSE)

### Topics Learned
- Cost Function
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Evaluating Regression Models

### Implementation
- Added MSE calculation to Student Performance AI.
- Compared actual and predicted marks.
- Evaluated model performance using MAE and MSE.

### Key Learning
Learned how MAE and MSE measure prediction errors and how cost functions help evaluate machine learning models.

### Project Progress
Improved the Student Performance AI model by adding another evaluation metric.

## Day 17 - Implementing Gradient Descent

### Topics Learned
- Gradient Descent
- Learning Rate
- Iterations
- Gradients
- Parameter Optimization
- Cost Function (MSE)

### Implementation
- Implemented Gradient Descent manually using NumPy.
- Created prediction and cost functions.
- Updated slope and intercept using calculated gradients.
- Tracked MSE during training.
- Visualized actual data and the predicted regression line using Matplotlib.

### Results
- Final Slope: 9.9759
- Final Intercept: 0.0870
- Predicted Marks for 7 Hours: 69.9183
- Final MSE: 0.00138

### Key Learning
Learned how Gradient Descent adjusts model parameters step by step to minimize prediction errors.

### Project Progress
Implemented a manual Gradient Descent algorithm for the Student Performance AI project.

### Day 18: Model Evaluation

**Topics Learned:**
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score (Coefficient of Determination)
- Evaluating Linear Regression models

**Implementation:**
- Added MAE, MSE, RMSE and R² evaluation to the Student Performance AI project.
- Evaluated predictions using test data.
- Increased dataset size to obtain a meaningful R² calculation.

**Evaluation Results:**
- MAE: 0.8361
- MSE: 0.8225
- RMSE: 0.9069
- R² Score: 0.9994

**Key Takeaway:**
Learned how to measure prediction errors and evaluate the performance of a machine learning regression model.

### Day 19: Introduction to Streamlit – Building the First UI

**Topics Learned:**
- Introduction to Streamlit
- Installing and running Streamlit
- Creating interactive web applications using Python
- Page configuration using `st.set_page_config()`
- Displaying titles, text and messages
- Creating number input fields using `st.number_input()`
- Creating buttons using `st.button()`
- Conditional execution using `if`
- Displaying success messages using `st.success()`

**Implementation:**
- Created `app.py` for the Student Performance AI project.
- Built the first interactive webpage.
- Added Study Hours input.
- Added Attendance Percentage input.
- Added a Submit button.
- Displayed submitted student details.

**Key Takeaway:**

Learned how to transform a Python program into an interactive web application using Streamlit.

**Project Progress:**

Successfully created the first working UI for Student Performance AI.

## Day 20: Connecting the Streamlit UI with the ML Model

**Today's Goal:** Connect the Student Performance AI dashboard to the trained Linear Regression model.

### What I Learned
- Importing a trained ML model using Python.
- Creating a Pandas DataFrame from user input.
- Using `model.predict()` to generate predictions.
- Displaying predictions using Streamlit's `st.metric()`.
- Connecting the frontend UI with the machine learning model.

### Implementation
- Updated `app.py` to import the trained model from `model.py`.
- Collected study hours through the Streamlit interface.
- Passed student input to the trained model.
- Displayed predicted marks on the dashboard.

### Result
- Input Study Hours: 7
- Attendance: 75%
- Predicted Marks: 69.18

**Note:** The current model uses Study Hours as its prediction feature. Attendance is collected and displayed but is not yet used by the model.

**Day 20 Status:** Successfully connected the dashboard with the ML model!

## Day 21: Improving Student Performance AI Dashboard UI/UX

**Today's Goal:** Improve the dashboard layout and user experience using Streamlit.

### What I Learned
- Creating layouts using `st.columns()`.
- Adding headings using `st.header()`.
- Displaying descriptions using `st.caption()`.
- Separating sections using `st.divider()`.
- Highlighting important values using `st.metric()`.
- Creating a sidebar using `st.sidebar`.

### Improvements Made
- Arranged Study Hours and Attendance inputs side by side.
- Added a professional dashboard heading and description.
- Improved the prediction result section.
- Displayed prediction metrics in separate columns.
- Added a sidebar with project information.
- Improved the overall dashboard organization.

### Day 21 Status
Successfully improved the Student Performance AI dashboard UI/UX.


## Day 22 – Improving the Student Performance AI Dashboard

Today, I focused on improving the user interface and data visualization of my Student Performance AI project using Streamlit.

### What I implemented
- Updated the Streamlit page configuration with a wide layout.
- Organized student input fields inside a bordered container.
- Improved the AI prediction section with a cleaner layout.
- Added a full-width prediction button.
- Created a scatter plot to visualize the relationship between study hours and marks.
- Displayed the current AI prediction as a separate point on the chart.
- Added labels and explanations to distinguish actual sample data from AI predictions.

### Concepts learned
- Streamlit containers and layout management.
- `st.scatter_chart()` for data visualization.
- Using Pandas DataFrames to prepare chart data.
- Combining DataFrames using `pd.concat()`.
- Visualizing model predictions alongside sample data.

### Project progress
The Student Performance AI dashboard now provides a more organized interface, allows users to enter student details, generates marks predictions, and visualizes the relationship between study hours and marks.

**Technologies used:** Python, Pandas, Scikit-learn, Streamlit, Matplotlib.

**Note:** The current model uses study hours as its input feature. Attendance is collected and displayed in the interface but is not yet used by the prediction model.


## Day 23 – Prediction Insights and Responsible AI

Today, I improved the Student Performance AI dashboard by making model predictions easier to understand.

### What I implemented
- Added a progress bar to visualize predicted marks out of 100.
- Displayed a dynamic explanation based on the student's study hours.
- Added a model limitation notice to explain that predictions are estimates.
- Clarified that attendance is collected by the dashboard but is not currently used by the prediction model.
- Tested the dashboard using different study-hour inputs.

### Concepts learned
- Streamlit progress bars using `st.progress()`.
- Python conditional and value-handling concepts.
- Dynamic text using Python f-strings.
- Communicating AI predictions clearly.
- Responsible AI and model transparency.


### Key learning
An AI application should not only generate predictions but also explain what those predictions mean and communicate its limitations to users.