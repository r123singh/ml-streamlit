# Predict box office revenue based on budget, genre, and director.
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


def train_model():
    df = pd.read_csv("IMDB-Movie-Data.csv")

    # Convert the genre column to a categorical variable
    df["Genre"] = pd.Categorical(df["Genre"])
    # Convert the director column to a categorical variable
    df["Director"] = pd.Categorical(df["Director"]) 
    # Convert the revenue column to a float
    df["Revenue (Millions)"] = df["Revenue (Millions)"].astype(float)

    # drop the rows with missing values
    df = df.dropna()

    # Split the data into training and testing sets
    X = df[["Genre", "Director"]]
    y = df["Revenue (Millions)"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train the model
    model = LinearRegression()
    # handle conversion of comedy, romance, action, etc to numbers
    X_train = X_train.apply(lambda x: pd.Categorical(x).codes)
    X_test = X_test.apply(lambda x: pd.Categorical(x).codes)    
    # Train the model
    model.fit(X_train, y_train)
    return model

def main():
    st.title("🎥 Movie Box Office Revenue Predictor")
    st.write("--- This app predicts the box office revenue of a movie based on the budget, genre, and director.")
    model = train_model()
    df = pd.read_csv("IMDB-Movie-Data.csv")

    # input form for the user to enter the budget, genre, and director
    genre = st.selectbox("Select the genre of the movie", df["Genre"].unique())
    director = st.selectbox("Select the director of the movie", df["Director"].unique())

    # Predict the revenue of the movie
    if st.button("Predict Revenue"):
        # Convert the genre and director to numbers
        genre_code = pd.Categorical(genre).codes[0]
        director_code = pd.Categorical(director).codes[0]
        revenue = model.predict([[genre_code, director_code]])
        st.write(f"The predicted revenue of the movie is ${revenue[0]:.2f} million")
        #Scatter plot
        #  Show the data
        fig = plt.figure(figsize=(10, 6))
        sns.scatterplot(x="Genre", y="Revenue (Millions)", data=df)
        plt.title("Revenue vs Genre")
        plt.xlabel("Genre")
        plt.ylabel("Revenue (Millions)")
        plt.show()
        st.pyplot(fig)

main()
    







