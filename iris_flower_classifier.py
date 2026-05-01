# Iris Flower Classifier
# Import the necessary libraries
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from vega_datasets import data
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load the iris dataset
df = data.iris()
# Display the first 5 rows of the dataset
st.write("Iris Flower Dataset")
st.write(df.head())

# Split the data into training and testing sets
# Convert the data to a numpy array 
X = df[['petalLength', 'petalWidth']]
y = df['species']
# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = SVC()
model.fit(X_train, y_train) 

# Make predictions on the test set
y_pred = model.predict(X_test)

# Display the predictions
st.write("Predictions")
st.write(y_pred)

# Display the accuracy of the model
st.write("Accuracy")
st.write(accuracy_score(y_test, y_pred))

# Display the confusion matrix
st.write("Confusion Matrix")
st.write(confusion_matrix(y_test, y_pred))

# Display the classification report
st.write("Classification Report")
st.write(classification_report(y_test, y_pred))


# user input form for the petal length and petal width. The form has a border proper interface

with st.form("Iris Flower Prediction", border=True):
    petal_length = st.number_input("Enter the petal length")
    petal_width = st.number_input("Enter the petal width")
    submit_button = st.form_submit_button("Predict")

# make a prediction
if submit_button:
    prediction = model.predict([[petal_length, petal_width]])
    st.write(prediction)

